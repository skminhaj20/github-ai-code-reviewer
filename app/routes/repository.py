from fastapi import APIRouter, HTTPException
import httpx

from app.services.github_service import (
    fetch_repository_details,
    fetch_pull_requests,
    fetch_pull_request_files
)

router = APIRouter()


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

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=404,
            detail="Repository not found or unavailable"
        )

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

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=404,
            detail="Repository not found or unavailable"
        )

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

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=404,
            detail="Pull request not found"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to GitHub"
        )