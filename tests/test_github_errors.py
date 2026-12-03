import pytest
import httpx

from fastapi import HTTPException
from app.routes.repository import handle_github_error


def create_github_error(status_code, headers=None):

    request = httpx.Request("GET", "https://api.github.com")

    response = httpx.Response(
        status_code=status_code,
        headers=headers,
        request=request
    )

    return httpx.HTTPStatusError(
        "GitHub API error",
        request=request,
        response=response
    )


@pytest.mark.parametrize("status_code, expected_status", [
    (404, 404),
    (401, 502),
    (500, 502)
])
def test_github_error_status_codes(status_code, expected_status):

    error = create_github_error(status_code)

    with pytest.raises(HTTPException) as exc:
        handle_github_error(error)

    assert exc.value.status_code == expected_status


def test_github_rate_limit_error():

    error = create_github_error(
        403,
        {"X-RateLimit-Remaining": "0"}
    )

    with pytest.raises(HTTPException) as exc:
        handle_github_error(error)

    assert exc.value.status_code == 429


def test_github_forbidden_error():

    error = create_github_error(403)

    with pytest.raises(HTTPException) as exc:
        handle_github_error(error)

    assert exc.value.status_code == 403