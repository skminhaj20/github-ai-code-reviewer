from unittest.mock import patch

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_review_endpoint():

    mock_review = {
        "summary": "Code review completed.",
        "findings": [],
        "total_files": 2,
        "analyzed_files": 2,
        "skipped_files": []
    }

    with patch(
        "app.routes.review.review_pull_request",
        return_value=mock_review
    ):
        response = client.post(
            "/api/reviews",
            json={
                "github_url": "https://github.com/psf/requests-html/pull/612"
            }
        )

    assert response.status_code == 200
    assert response.json()["repository"] == "psf/requests-html"
    assert response.json()["pull_number"] == 612
    assert response.json()["reviews"]["summary"] == "Code review completed."

def test_get_review_history():

    response = client.get(
        "/api/repositories/psf/requests-html/reviews"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["repository"] == "psf/requests-html"
    assert data["total_reviews"] >= 1
    assert len(data["reviews"]) >= 1

    review = data["reviews"][0]

    assert "review_id" in review
    assert "pull_number" in review
    assert "summary" in review
    assert "created_at" in review
    assert "findings" in review