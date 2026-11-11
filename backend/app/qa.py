from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Dict, List

import faiss
import numpy as np
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.auth import require_api_auth
from app.llm import call_llm

router = APIRouter(prefix="/qa", tags=["qa"])


class QARequest(BaseModel):
    query: str = Field(min_length=1, max_length=8000)
    k: int = Field(default=5, ge=1, le=20)


class QAResponse(BaseModel):
    answer: str
    sources: List[str]


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = PROJECT_ROOT / "data" / "faiss.index"
METADATA_PATH = PROJECT_ROOT / "data" / "doc_metadata.json"


def _load_index():
    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise HTTPException(status_code=503, detail="QA index not built yet. Build the index first.")
    try:
        index = faiss.read_index(str(INDEX_PATH))
        with METADATA_PATH.open("r", encoding="utf-8") as f:
            metadata = json.load(f)
    except (OSError, ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=503, detail="QA index is unavailable or invalid.") from exc
    return index, metadata


def _embed_query(query: str) -> np.ndarray:
    from openai import OpenAI

    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPEN_AI_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="Embedding service is not configured.")

    try:
        result = OpenAI(api_key=api_key).embeddings.create(
            model="text-embedding-3-small", input=[query]
        )
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Embedding service is temporarily unavailable.") from exc
    return np.asarray([result.data[0].embedding], dtype="float32")


def _retrieve(query: str, k: int = 5) -> List[str]:
    index, metadata = _load_index()
    docs = metadata.get("docs", [])
    if not docs:
        return []
    _, ids = index.search(_embed_query(query), min(k, len(docs)))
    return [docs[int(doc_id)] for doc_id in ids[0] if 0 <= int(doc_id) < len(docs)]


def build_prompt(question: str, contexts: List[str]) -> str:
    context_block = "\n\n".join(f"Context {i + 1}:\n{ctx}" for i, ctx in enumerate(contexts))
    return (
        "You are a careful research assistant. Use only the provided context. "
        "If it is insufficient, say so. This is general information, not medical advice.\n\n"
        f"{context_block}\n\nQuestion: {question}\n\nAnswer:"
    )


@router.post("", response_model=QAResponse)
def ask_question(
    payload: QARequest,
    _principal: Dict = Depends(require_api_auth),
) -> QAResponse:
    query = payload.query.strip()
    if not query:
        raise HTTPException(status_code=400, detail="Query is required.")
    contexts = _retrieve(query, k=payload.k)
    if not contexts:
        raise HTTPException(status_code=503, detail="No indexed data available for retrieval.")
    answer = call_llm(build_prompt(query, contexts), goals=[], context={"retrieved_count": len(contexts)})
    return QAResponse(answer=answer, sources=contexts)
