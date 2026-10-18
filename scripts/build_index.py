from __future__ import annotations

import json
import hashlib
from pathlib import Path
from typing import Iterable, List

import faiss
import numpy as np
import pandas as pd
from openai import OpenAI


def build_documents_from_csv(csv_paths: Iterable[str], sample_rows: int | None = None) -> list[dict]:
    docs: list[dict] = []
    doc_id = 0
    for csv_path in csv_paths:
        df = pd.read_csv(csv_path, nrows=sample_rows)
        for idx, row in df.iterrows():
            text = " | ".join(f"{key}: {value}" for key, value in row.items() if not pd.isna(value))
            if not text:
                continue
            sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
            docs.append({
                "doc_id": doc_id,
                "text": text,
                "source_file": Path(csv_path).name,
                "row_index": int(idx),
                "sha256": sha,
            })
            doc_id += 1
    return docs


def embed_texts(texts: list[str], batch_size: int = 32) -> np.ndarray:
    api_key = os.getenv("OPEN_AI_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPEN_AI_KEY is not configured for embedding generation.")

    client = OpenAI(api_key=api_key)
    embeddings: list[list[float]] = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        response = client.embeddings.create(model="text-embedding-3-small", input=batch)
        embeddings.extend([item.embedding for item in response.data])
    return np.asarray(embeddings, dtype="float32")


def build_faiss_index(csv_paths: Iterable[str], sample_rows: int | None = None, output_dir: str = "data") -> dict:
    docs = build_documents_from_csv(csv_paths, sample_rows=sample_rows)
    if not docs:
        raise ValueError("No documents could be built from the provided CSV files.")

    texts = [d["text"] for d in docs]
    vectors = embed_texts(texts)
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(out_dir / "faiss.index"))

    # save metadata as list of objects
    metadata = docs
    with (out_dir / "doc_metadata.json").open("w", encoding="utf-8") as fh:
        json.dump(metadata, fh)

    return {"vector_count": len(docs), "index_path": str(out_dir / "faiss.index")}


if __name__ == "__main__":
    import argparse, glob, os
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data/kaggle/nhanes")
    parser.add_argument("--sample-rows", type=int, default=None)
    parser.add_argument("--output-dir", default="data")
    args = parser.parse_args()
    csv_files = sorted(glob.glob(os.path.join(args.data_dir, "*.csv")))
    print('Found', len(csv_files), 'csv files')
    build_faiss_index(csv_files, sample_rows=args.sample_rows, output_dir=args.output_dir)
