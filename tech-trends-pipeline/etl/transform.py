import pandas as pd


def transform_repositories(repos):

    cleaned_data = []

    for repo in repos:

        cleaned_repo = {
            "repo_name": repo.get("name"),
            "owner": repo.get("owner", {}).get("login"),
            "language": repo.get("language"),
            "stars": repo.get("stargazers_count"),
            "forks": repo.get("forks_count"),
            "issues": repo.get("open_issues_count"),
            "created_at": repo.get("created_at")
        }

        cleaned_data.append(cleaned_repo)

    df = pd.DataFrame(cleaned_data)

    df["language"] = df["language"].fillna("Unknown")

    df["created_at"] = pd.to_datetime(df["created_at"]).dt.date

    return df


if __name__ == "__main__":

    from extract import extract_github_repositories

    repos = extract_github_repositories()

    df = transform_repositories(repos)

    print(df.head())