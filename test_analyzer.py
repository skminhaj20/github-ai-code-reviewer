from app.ai.analyzer import analyze_code

sample_code = """
def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)
"""

review = analyze_code(sample_code)

print("AI CODE REVIEW:")
print(review)