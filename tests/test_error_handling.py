from unittest.mock import patch, MagicMock

import pytest
from fastapi import HTTPException

from app.routes.review import create_review, ReviewRequest
from app.services.gemini_service import GeminiAPIError


def test_gemini_503_error():

    request = ReviewRequest(
        github_url="https://github.com/owner/repo/pull/1"
    )

    db = MagicMock()

    with patch(
        "app.routes.review.review_pull_request",
        side_effect=GeminiAPIError(503, "Gemini overloaded")
    ):

        with pytest.raises(HTTPException) as error:
            create_review(request, db)

    assert error.value.status_code == 503
    assert error.value.detail == (
        "AI service is temporarily unavailable. Please try again later."
    )

    db.rollback.assert_called_once()