from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, List

import faiss
import numpy as np
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.llm import call_llm

router = APIRouter(prefix="/qa", tags=["qa"])


class QARequest(BaseModel):
    query: str
    k: int = 5


class Source(BaseModel):
    doc_id: int
    sha256: str
    source_file: str
    row_index: int
    snippet: str


class QAResponse(BaseModel):
    answer: str
    sources: list[Source]


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = PROJECT_ROOT / "data" / "faiss.index"
METADATA_PATH = PROJECT_ROOT / "data" / "doc_metadata.json"


def _load_index():
    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise HTTPException(status_code=503, detail="QA index not built yet. Run the index builder first.")
    index = faiss.read_index(str(INDEX_PATH))
    with METADATA_PATH.open("r", encoding="utf-8") as f:
        metadata = json.load(f)
    return index, metadata


def _embed_query(query: str) -> np.ndarray:
    from openai import OpenAI

    api_key = os.getenv("OPEN_AI_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="OPEN_AI_KEY is not configured.")

    client = OpenAI(api_key=api_key)
    result = client.embeddings.create(model="text-embedding-3-small", input=[query])
    embedding = result.data[0].embedding
    return np.asarray([embedding], dtype="float32")


def _retrieve(query: str, k: int = 5) -> list[dict]:
    index, metadata = _load_index()
    docs = metadata
    if not docs:
        return []
    q = _embed_query(query)
    distances, ids = index.search(q, min(k, len(docs)))
    retrieved = []
    for doc_id in ids[0]:
        if 0 <= int(doc_id) < len(docs):
            doc = docs[int(doc_id)]
            retrieved.append(doc)
    return retrieved


def build_prompt(question: str, contexts: list[str]) -> str:
    context_block = "\n\n".join(f"Context {i + 1}:\n{ctx}" for i, ctx in enumerate(contexts))
    return (
        "You are a careful research assistant. Use only the provided context when answering. "
        "If the context is insufficient, say so briefly.\n\n"
        f"{context_block}\n\nQuestion: {question}\n\nAnswer:"
    )


@router.post("", response_model=QAResponse)
def ask_question(payload: QARequest) -> QAResponse:
    if not payload.query or not payload.query.strip():
        raise HTTPException(status_code=400, detail="Query is required.")

    contexts = _retrieve(payload.query.strip(), k=payload.k)
    if not contexts:
        raise HTTPException(status_code=503, detail="No indexed data available for retrieval.")

    prompt = build_prompt(payload.query.strip(), [c["text"] for c in contexts])
    answer = call_llm(prompt, goals=[], context={"retrieved_count": len(contexts)})

    sources = []
    for c in contexts:
        snippet = c["text"][:400]
        sources.append({
            "doc_id": c["doc_id"],
            "sha256": c["sha256"],
            "source_file": c["source_file"],
            "row_index": c["row_index"],
            "snippet": snippet,
        })

    return QAResponse(answer=answer, sources=sources)
