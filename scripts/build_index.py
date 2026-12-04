from __future__ import annotations

import argparse
import glob
import os
from pathlib import Path

from app.qa import build_faiss_index


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a FAISS index from NHANES CSV files.")
    parser.add_argument("--data-dir", default="data/kaggle/nhanes")
    parser.add_argument("--sample-rows", type=int, default=None)
    parser.add_argument("--output-dir", default="data")
    args = parser.parse_args()

    csv_files = sorted(glob.glob(os.path.join(args.data_dir, "*.csv")))
    if not csv_files:
        raise SystemExit(f"No CSV files found in {args.data_dir}. Run scripts/fetch_nhanes.py first.")

    print(f"Found {len(csv_files)} CSV files. Building index...")
    result = build_faiss_index(csv_files, sample_rows=args.sample_rows, output_dir=args.output_dir)
    print(f"Built FAISS index with {result['vector_count']} vectors: {result['index_path']}")


if __name__ == "__main__":
    main()
