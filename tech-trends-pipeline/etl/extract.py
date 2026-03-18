import requests
from datetime import datetime, timedelta

def extract_github_repositories(github_token: str | None = None):

    last_week = datetime.now() - timedelta(days=7)
    date_string = last_week.strftime("%Y-%m-%d")
    url = "https://api.github.com/search/repositories"

    params = {
        "q": f"created:>{date_string}",
        "sort": "stars",
        "order": "desc",
        "per_page": 30
    }

    headers = {}
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"
        headers["Accept"] = "application/vnd.github+json"

    response = requests.get(url, params=params, headers=headers, timeout=30)
    response.raise_for_status()

    data = response.json()

    return data["items"]

if __name__ == "__main__":

    repos = extract_github_repositories()

    for repo in repos[:5]:
        print(repo["name"], repo["stargazers_count"])

    