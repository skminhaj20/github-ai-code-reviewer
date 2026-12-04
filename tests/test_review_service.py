from unittest.mock import patch

from app.services.review_service import review_pull_request
from app.schemas.review_schema import CodeReview


@patch("app.services.review_service.analyze_code")
@patch("app.services.review_service.fetch_pull_request_files")
@patch("app.services.review_service.fetch_pull_request_details")
def test_review_pull_request_passes_pr_details(
    mock_pr_details,
    mock_files,
    mock_analyze
):

    pr_details = {
        "number": 10,
        "title": "Fix login validation",
        "description": "Improve login validation.",
        "author": "testuser",
        "base_branch": "main",
        "head_branch": "feature-login",
        "state": "open",
        "url": "https://github.com/owner/repo/pull/10"
    }

    mock_pr_details.return_value = pr_details

    mock_files.return_value = [
        {
            "filename": "login.py",
            "patch": "@@ -1,2 +1,3 @@\n+ validate_user()"
        }
    ]

    mock_analyze.return_value = CodeReview(
        summary="No major issues found.",
        findings=[]
    )

    result = review_pull_request("owner", "repo", 10)

    mock_analyze.assert_called_once_with(
        [
            {
                "filename": "login.py",
                "patch": "@@ -1,2 +1,3 @@\n+ validate_user()"
            }
        ],
        pr_details
    )

    assert result["summary"] == "No major issues found."
    assert result["total_files"] == 1
    assert result["analyzed_files"] == 1
    assert result["pull_request"] == pr_details

@patch("app.services.review_service.analyze_code")
@patch("app.services.review_service.fetch_pull_request_files")
@patch("app.services.review_service.fetch_pull_request_details")
def test_review_without_analyzable_files(
    mock_pr_details,
    mock_files,
    mock_analyze
):
    pr_details = {
        "number": 10,
        "title": "Update documentation",
        "description": "Documentation changes only.",
        "author": "testuser",
        "base_branch": "main",
        "head_branch": "docs-update",
        "state": "open",
        "url": "https://github.com/owner/repo/pull/10"
    }

    mock_pr_details.return_value = pr_details

    mock_files.return_value = [
        {
            "filename": "README.md",
            "status": "modified"
        }
    ]

    result = review_pull_request("owner", "repo", 10)

    assert result["pull_request"] == pr_details
    assert result["total_files"] == 1
    assert result["analyzed_files"] == 0
    assert result["findings"] == []

    mock_analyze.assert_not_called()