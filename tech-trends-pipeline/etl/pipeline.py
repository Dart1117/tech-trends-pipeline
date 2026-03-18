from __future__ import annotations

import os

import pandas as pd

from etl.extract import extract_github_repositories
from etl.transform import transform_repositories
from etl.load import load_data


def run_pipeline() -> None:
    repos = extract_github_repositories(github_token=os.getenv("GITHUB_TOKEN") or None)
    df = transform_repositories(repos)
    load_data(df)


if __name__ == "__main__":
    run_pipeline()
    print("Data loaded successfully!")

