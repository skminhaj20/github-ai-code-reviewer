from app.schemas.review_schema import CodeReview


def test_valid_review_schema():

    sample_review = {
        "summary": "Found one potential bug.",
        "findings": [
            {
                "severity": "HIGH",
                "category": "BUG",
                "file": "example.py",
                "line": 5,
                "issue": "Division by zero",
                "explanation": "The function does not handle empty input.",
                "suggested_fix": "Check whether the list is empty before division."
            }
        ]
    }

    review = CodeReview.model_validate(sample_review)

    assert review.summary == "Found one potential bug."
    assert len(review.findings) == 1
    assert review.findings[0].severity == "HIGH"