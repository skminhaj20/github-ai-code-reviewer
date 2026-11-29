from fastapi import APIRouter, HTTPException
import httpx

from app.services.github_service import (
    fetch_repository_details,
    fetch_pull_requests,
    fetch_pull_request_files
)

router = APIRouter()

def handle_github_error(error: httpx.HTTPStatusError):

    status_code = error.response.status_code

    if status_code == 404:
        raise HTTPException(
            status_code=404,
            detail="GitHub resource not found"
        )

    elif status_code == 403:
        remaining = error.response.headers.get("X-RateLimit-Remaining")

        if remaining == "0":
            raise HTTPException(
                status_code=429,
                detail="GitHub API rate limit exceeded"
            )

        raise HTTPException(
            status_code=403,
            detail="GitHub access forbidden"
        )

    elif status_code == 401:
        raise HTTPException(
            status_code=502,
            detail="GitHub authentication failed"
        )

    else:
        raise HTTPException(
            status_code=502,
            detail="GitHub API request failed"
        )

@router.get("/api/repositories/{owner}/{repo}")
def get_repository(owner: str, repo: str):

    try:
        data = fetch_repository_details(owner, repo)

        return {
            "name": data["name"],
            "full_name": data["full_name"],
            "description": data["description"],
            "language": data["language"],
            "stars": data["stargazers_count"],
            "forks": data["forks_count"],
            "url": data["html_url"]
        }

    except httpx.HTTPStatusError as error:
        handle_github_error(error)

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to GitHub"
        )

@router.get("/api/repositories/{owner}/{repo}/pulls")
def get_pull_requests(owner: str, repo: str):

    try:
        data = fetch_pull_requests(owner, repo)

        return [
            {
                "number": pr["number"],
                "title": pr["title"],
                "state": pr["state"],
                "user": pr["user"]["login"],
                "url": pr["html_url"]
            }
            for pr in data
        ]

    except httpx.HTTPStatusError as error:
        handle_github_error(error)

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to GitHub"
        )

@router.get("/api/repositories/{owner}/{repo}/pulls/{pull_number}/files")
def get_pull_request_files(owner: str, repo: str, pull_number: int):

    try:
        data = fetch_pull_request_files(owner, repo, pull_number)

        return [
            {
                "filename": file["filename"],
                "status": file["status"],
                "additions": file["additions"],
                "deletions": file["deletions"],
                "changes": file["changes"],
                "patch": file.get("patch")
            }
            for file in data
        ]

    except httpx.HTTPStatusError as error:
        handle_github_error(error)

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to GitHub"
        )