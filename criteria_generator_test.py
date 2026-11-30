from criteria_generator import generate_criteria
from criteria_generator import normalize_weights


decision_summary = """
Decision: 
I want to choose a cloud platform for deploying a small AI application.

Requirements: 
Python backend, scalable API, database, AI model integration.

Constraints: 
Low initial cost, beginner-friendly, and easy deployment.
"""

print("Generating decision criteria...\n")

result = generate_criteria(decision_summary)

normalized_criteria = normalize_weights(
    result.criteria
)

print("===== DECISION CRITERIA =====")

for criterion in normalized_criteria:
    print(f"\n{criterion['name']}")
    print(f"Weight: {criterion['weight']}%")
    print(f"Description: {criterion['description']}")
    print(f"Reason: {criterion['rationale']}")

print("\n===== EXPLANATION =====")
print(result.explanation)

print("\nTotal weight:",
      sum(item["weight"] for item in normalized_criteria))