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

    with patch(
        "app.ai.analyzer.generate_ai_response",
        return_value=mock_response
    ):
        review = analyze_code(file_changes)

    assert review.summary == "Found one potential bug."
    assert len(review.findings) == 1
    assert review.findings[0].category == "BUG"
    assert review.findings[0].severity == "HIGH"