from unittest.mock import patch

from app.ai.analyzer import analyze_code


def test_analyze_code():

    mock_response = '''
    {
        "summary": "Found one potential bug.",
        "findings": [
            {
                "severity": "HIGH",
                "category": "BUG",
                "file": "example.py",
                "line": 5,
                "issue": "Possible division by zero",
                "explanation": "The function does not handle an empty list.",
                "suggested_fix": "Check whether the list is empty before dividing."
            }
        ]
    }
    '''

    file_changes = [
        {
            "filename": "example.py",
            "patch": "@@ -1,3 +1,4 @@\n+ return total / len(numbers)"
        }
    ]

    pr_details = {
        "title": "Fix login validation",
        "description": "Improves input validation in the login module.",
        "author": "testuser",
        "base_branch": "main",
        "head_branch": "feature-login"
    }

    with patch(
        "app.ai.analyzer.generate_ai_response",
        return_value=mock_response
    ) as mock_ai:

        review = analyze_code(file_changes, pr_details)

        prompt = mock_ai.call_args[0][0]

        assert "Fix login validation" in prompt
        assert "Improves input validation in the login module." in prompt
        assert "testuser" in prompt
        assert "main" in prompt
        assert "feature-login" in prompt

    assert review.summary == "Found one potential bug."
    assert len(review.findings) == 1
    assert review.findings[0].category == "BUG"
    assert review.findings[0].severity == "HIGH"

def test_analyze_code_without_pr_description():

    file_changes = [
        {
            "filename": "example.py",
            "patch": "@@ -1,2 +1,3 @@\n+ print('Hello')"
        }
    ]

    pr_details = {
        "title": "Add print statement",
        "description": None,
        "author": "testuser",
        "base_branch": "main",
        "head_branch": "feature-print"
    }

    mock_response = '''
    {
        "summary": "No major issues found.",
        "findings": []
    }
    '''

    with patch(
        "app.ai.analyzer.generate_ai_response",
        return_value=mock_response
    ) as mock_ai:

        analyze_code(file_changes, pr_details)

        prompt = mock_ai.call_args[0][0]

        assert "No description provided" in prompt