from app.services.gemini_service import generate_ai_response

response = generate_ai_response(
    "Explain what a Python function is in simple words."
)

print(response)