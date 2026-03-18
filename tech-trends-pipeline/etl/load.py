from sqlalchemy import create_engine, text
import pandas as pd
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@postgres:5432/warehouse")
engine = create_engine(DATABASE_URL)


def load_data(df):

    # Полная очистка таблиц перед загрузкой (чистый запуск каждый раз)
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE fact_repo_metrics RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE dim_repository RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE dim_date RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE dim_language RESTART IDENTITY CASCADE"))

    languages = df[["language"]].drop_duplicates()
    languages = languages.rename(columns={"language": "language_name"})


    languages.to_sql(
        "dim_language",
        engine,
        if_exists="append",
        index=False
    )

    dim_language = pd.read_sql("SELECT * FROM dim_language", engine)

    repos = df[["repo_name", "owner", "language"]]

    repos = repos.merge(
        dim_language,
        left_on="language",
        right_on ="language_name"
    )

    repos = repos[["repo_name", "owner", "language_id"]]

    repos.to_sql(
        "dim_repository",
        engine,
        if_exists="append",
        index=False
    )

    dim_repo = pd.read_sql("SELECT * FROM dim_repository", engine)

    dates = df[["created_at"]].drop_duplicates()

    dates.to_sql(
        "dim_date",
        engine,
        if_exists="append",
        index=False
    )

    dim_date = pd.read_sql("SELECT * FROM dim_date", engine)

    fact = df.merge(dim_repo, on=["repo_name", "owner"])
    fact = fact.merge(dim_date, left_on="created_at", right_on="created_at")

    fact = fact[[
        "repo_id",
        "date_id",
        "stars",
        "forks",
        "issues"
    ]]

    fact.to_sql(
        "fact_repo_metrics",
        engine,
        if_exists="append",
        index=False
    )


if __name__ == "__main__":

    from etl.transform import transform_repositories
    from etl.extract import extract_github_repositories

    repos = extract_github_repositories(github_token=os.getenv("GITHUB_TOKEN") or None)
    df = transform_repositories(repos)

    load_data(df)

    print("Data loaded successfully!")