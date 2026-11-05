from __future__ import annotations

import os
from pathlib import Path

from kaggle.api.kaggle_api_extended import KaggleApi


def main() -> None:
    dataset = "rileyzurrin/nhanes-2021-2023-public-data-and-codebooks"
    target_dir = Path("data/kaggle/nhanes")
    target_dir.mkdir(parents=True, exist_ok=True)

    username = os.getenv("KAGGLE_USERNAME")
    key = os.getenv("KAGGLE_KEY")
    if not username or not key:
        kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
        if not kaggle_json.exists():
            raise SystemExit(
                "Kaggle credentials not found. Add KAGGLE_USERNAME and KAGGLE_KEY or place kaggle.json in ~/.kaggle/kaggle.json."
            )

    api = KaggleApi()
    api.authenticate()
    api.dataset_download_files(dataset, path=str(target_dir), unzip=True)
    print(f"Downloaded dataset to: {target_dir}")


if __name__ == "__main__":
    main()
