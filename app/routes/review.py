from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, HttpUrl
from urllib.parse import urlparse
from sqlalchemy.orm import Session

from app.services.gemini_service import GeminiAPIError
from app.services.review_service import review_pull_request
from app.database.dependencies import get_db
from app.database.models import Repository, Review, Finding
import httpx

router = APIRouter()


class ReviewRequest(BaseModel):
    github_url: HttpUrl


@router.post("/api/reviews", status_code=status.HTTP_200_OK)
def create_review(
    request: ReviewRequest,
    db: Session = Depends(get_db)
):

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

        # Find the repository in the database
        full_name = f"{owner}/{repo}"

        repository = db.query(Repository).filter(
            Repository.full_name == full_name
        ).first()

        # Create repository record if it doesn't exist
        if not repository:
            repository = Repository(
                owner=owner,
                name=repo,
                full_name=full_name,
                html_url=f"https://github.com/{full_name}"
            )

            db.add(repository)
            db.flush()

        # Save the AI review
        review_record = Review(
            repository_id=repository.id,
            pull_number=pull_number,
            summary=reviews["summary"]
        )

        db.add(review_record)
        db.flush()

        # Save individual findings
        for finding in reviews["findings"]:

            finding_record = Finding(
                review_id=review_record.id,
                severity=finding["severity"],
                category=finding["category"],
                file=finding["file"],
                line=finding["line"],
                issue=finding["issue"],
                explanation=finding["explanation"],
                suggested_fix=finding["suggested_fix"]
            )

            db.add(finding_record)

        db.commit()

        return {
            "message": "Pull request review completed and saved",
            "repository": full_name,
            "pull_number": pull_number,
            "reviews": reviews
        }

    except GeminiAPIError as error:

        print(f"Gemini API Error: {error.status_code} - {error.message}")

        db.rollback()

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

        db.rollback()

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except HTTPException:
        db.rollback()
        raise

    except httpx.HTTPStatusError as error:
        db.rollback()

        if error.response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Pull request not found or repository is inaccessible."
            )

        raise HTTPException(
            status_code=502,
            detail="GitHub API request failed."
        ) 
    except Exception as e:
        db.rollback()

        print("REVIEW ERROR:", repr(e))

        raise
    

@router.get("/api/repositories/{owner}/{repo}/reviews")
def get_review_history(
    owner: str,
    repo: str,
    db: Session = Depends(get_db)
):

    full_name = f"{owner}/{repo}"

    repository = db.query(Repository).filter(
        Repository.full_name == full_name
    ).first()

    if not repository:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )

    review_history = []

    for review in repository.reviews:

        review_history.append({
            "review_id": review.id,
            "pull_number": review.pull_number,
            "summary": review.summary,
            "created_at": review.created_at.isoformat(),
            "findings": [
                {
                    "severity": finding.severity,
                    "category": finding.category,
                    "file": finding.file,
                    "line": finding.line,
                    "issue": finding.issue,
                    "explanation": finding.explanation,
                    "suggested_fix": finding.suggested_fix
                }
                for finding in review.findings
            ]
        })

    return {
        "repository": full_name,
        "total_reviews": len(review_history),
        "reviews": review_history
    }