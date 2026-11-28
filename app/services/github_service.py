import httpx


def fetch_repository_details(owner: str, repo: str):

    url = f"https://api.github.com/repos/{owner}/{repo}"

    response = httpx.get(url, timeout=10.0)

    response.raise_for_status()

    return response.json()

def fetch_pull_requests(owner: str, repo: str):

    url = f"https://api.github.com/repos/{owner}/{repo}/pulls"

    response = httpx.get(url, timeout=10.0)

    response.raise_for_status()

    return response.json()

def fetch_pull_request_files(owner: str, repo: str, pull_number: int):

    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pull_number}/files"

    response = httpx.get(url, timeout=10.0)

    response.raise_for_status()

    return response.json()