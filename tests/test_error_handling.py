from unittest.mock import patch

from fastapi import HTTPException

from app.routes.review import create_review, ReviewRequest
from app.services.gemini_service import GeminiAPIError


def test_gemini_503_error():

    request = ReviewRequest(
        github_url="https://github.com/owner/repo/pull/1"
    )

    with patch(
        "app.routes.review.review_pull_request",
        side_effect=GeminiAPIError(503, "Gemini overloaded")
    ):

        try:
            create_review(request)

        except HTTPException as error:
            assert error.status_code == 503
            assert error.detail == (
                "AI service is temporarily unavailable. Please try again later."
            )