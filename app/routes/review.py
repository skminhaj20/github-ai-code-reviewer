from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, HttpUrl
from urllib.parse import urlparse

from app.services.gemini_service import GeminiAPIError
from app.services.review_service import review_pull_request

router = APIRouter()


class ReviewRequest(BaseModel):
    github_url: HttpUrl


@router.post("/api/reviews", status_code=status.HTTP_200_OK)
def create_review(request: ReviewRequest):

    parsed_url = urlparse(str(request.github_url))
    parts = parsed_url.path.strip("/").split("/")

    if (
        parsed_url.scheme != "https"
        or parsed_url.hostname != "github.com"
        or parsed_url.port is not None
        or parsed_url.username is not None
        or parsed_url.password is not None
        or parsed_url.query
        or parsed_url.fragment
        or len(parts) != 4
        or not all(parts)
        or parts[2] != "pull"
        or not parts[3].isdigit()
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid GitHub pull request URL"
        )

    owner = parts[0]
    repo = parts[1]
    pull_number = int(parts[3])

    try:
        reviews = review_pull_request(owner, repo, pull_number)

        return {
            "message": "Pull request review completed",
            "repository": f"{owner}/{repo}",
            "pull_number": pull_number,
            "reviews": reviews
        }
    except GeminiAPIError as error:

        if error.status_code in (429, 503):
            raise HTTPException(
                status_code=503,
                detail="AI service is temporarily unavailable. Please try again later."
            )

        raise HTTPException(
            status_code=502,
            detail="AI service request failed."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while reviewing the pull request."
        )