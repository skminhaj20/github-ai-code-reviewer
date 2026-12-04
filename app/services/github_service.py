import os
from dotenv import load_dotenv

load_dotenv()


def get_github_headers():

    token = os.getenv("GITHUB_TOKEN")

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    return headers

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

def fetch_pull_request_details(owner: str, repo: str, pull_number: int):

    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pull_number}"

    response = httpx.get(
        url,
        headers=get_github_headers(),
        timeout=10.0
    )

    response.raise_for_status()

    data = response.json()

    return {
        "number": data["number"],
        "title": data["title"],
        "description": data["body"],
        "state": data["state"],
        "author": data["user"]["login"],
        "base_branch": data["base"]["ref"],
        "head_branch": data["head"]["ref"],
        "url": data["html_url"]
    }