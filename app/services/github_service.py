import httpx


def fetch_repository_details(owner: str, repo: str):

    url = f"https://api.github.com/repos/{owner}/{repo}"

    response = httpx.get(url, timeout=10.0)

    response.raise_for_status()

    return response.json()

def fetch_pull_requests(owner: str, repo: str):

    url = f"https://api.github.com/repos/{owner}/{repo}/pulls"

    all_pulls = []
    page = 1

    while True:
        response = httpx.get(
            url,
            params={
                "per_page": 100,
                "page": page,
                "state": "all"
            },
            timeout=10.0
        )

        response.raise_for_status()

        pulls = response.json()

        all_pulls.extend(pulls)

        if len(pulls) < 100:
            break

        page += 1

    return all_pulls

def fetch_pull_request_files(owner: str, repo: str, pull_number: int):

    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pull_number}/files"

    all_files = []
    page = 1

    while True:
        response = httpx.get(
            url,
            params={
                "per_page": 100,
                "page": page
            },
            timeout=10.0
        )

        response.raise_for_status()

        files = response.json()

        all_files.extend(files)

        if len(files) < 100:
            break

        page += 1

    return all_files