import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai import errors

load_dotenv()


class GeminiAPIError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(message)


def generate_ai_response(prompt: str):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found")

    client = genai.Client(api_key=api_key)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        return response.text

    except errors.APIError as error:
        raise GeminiAPIError(
            status_code=error.code,
            message=error.message
        ) from error