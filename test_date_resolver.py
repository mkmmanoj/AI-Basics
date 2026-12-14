

from services.date_resolver import DateResolver

resolver = DateResolver()

questions = [
    "What was the policy in January 2025?",
    "What was the policy in February 2024?",
    "What was the policy in February?",
    "What was the policy in December 2026?"
]

for question in questions:
    result = resolver.resolve(question)

    print(f"\nQuestion: {question}")
    print(f"Result:   {result}")
