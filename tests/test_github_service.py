from unittest.mock import patch, Mock

from app.services.github_service import (
    fetch_repository_details,
    fetch_pull_requests,
    fetch_pull_request_files,
    fetch_pull_request_details
)


@patch("app.services.github_service.httpx.get")
def test_fetch_repository_details(mock_get):

    mock_response = Mock()
    mock_response.json.return_value = {
        "name": "requests-html",
        "full_name": "psf/requests-html"
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_repository_details("psf", "requests-html")

    assert result["name"] == "requests-html"
    assert result["full_name"] == "psf/requests-html"


@patch("app.services.github_service.httpx.get")
def test_fetch_pull_requests(mock_get):

    mock_response = Mock()
    mock_response.json.return_value = [
        {"number": 612},
        {"number": 613}
    ]

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_pull_requests("psf", "requests-html")

    assert len(result) == 2
    assert result[0]["number"] == 612


@patch("app.services.github_service.httpx.get")
def test_fetch_pull_request_files(mock_get):

    mock_response = Mock()
    mock_response.json.return_value = [
        {
            "filename": "example.py",
            "status": "modified",
            "patch": "@@ -1 +1 @@"
        }
    ]

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_pull_request_files(
        "psf", "requests-html", 612
    )

    assert len(result) == 1
    assert result[0]["filename"] == "example.py"

@patch("app.services.github_service.httpx.get")
def test_fetch_pull_request_details(mock_get):

    mock_response = Mock()

    mock_response.json.return_value = {
        "number": 612,
        "title": "Improve request handling",
        "body": "Fix request handling issues.",
        "state": "open",
        "user": {"login": "minhaj"},
        "base": {"ref": "main"},
        "head": {"ref": "feature-branch"},
        "html_url": "https://github.com/psf/requests-html/pull/612"
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_pull_request_details(
        "psf", "requests-html", 612
    )

    assert result["number"] == 612
    assert result["title"] == "Improve request handling"
    assert result["author"] == "minhaj"
    assert result["base_branch"] == "main"
    assert result["head_branch"] == "feature-branch"