from app.services.gemini_service import generate_ai_response


def analyze_code(code: str):

    prompt = f"""
    You are an experienced software engineer performing a code review.

    Analyze the following code for:

    1. Bugs and logical errors
    2. Security vulnerabilities
    3. Performance issues
    4. Code quality and best practices

    For every issue found, explain:
    - The problem
    - Why it is a problem
    - How to fix it

    If no issues are found, clearly mention that.

    Code to review:

    ```python
    {code}
    ```
    """

    return generate_ai_response(prompt)