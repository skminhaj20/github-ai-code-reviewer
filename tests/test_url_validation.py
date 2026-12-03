from unittest.mock import patch, MagicMock

import pytest
from fastapi import HTTPException

from app.routes.review import create_review, ReviewRequest


def test_valid_github_pr_url():

    request = ReviewRequest(
        github_url="https://github.com/psf/requests-html/pull/612"
    )

    mock_review = {
        "summary": "Test review",
        "findings": []
    }

    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None

    with patch(
        "app.routes.review.review_pull_request",
        return_value=mock_review
    ):
        result = create_review(request, db)

    assert result["repository"] == "psf/requests-html"
    assert result["pull_number"] == 612

    db.add.assert_called()
    db.commit.assert_called_once()


@pytest.mark.parametrize("url", [
    "http://github.com/psf/repo/pull/12",
    "https://github.com/psf/repo/pull/12?test=1",
    "https://github.com/psf/repo/issues/12",
    "https://example.com/psf/repo/pull/12"
])
def test_invalid_github_pr_url(url):

    request = ReviewRequest(github_url=url)

    with pytest.raises(HTTPException) as error:
        create_review(request)

    assert error.value.status_code == 400