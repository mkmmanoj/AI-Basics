
from services.llm_service import LLMService

llm = LLMService()

documents = [
    {
        "id": "leave-001",
        "title": "Annual Leave Policy",
        "department": "HR",
        "content": (
            "All full-time employees at Acme Technologies "
            "receive 20 paid leave days annually. "
            "Employees must submit leave requests through "
            "the HR portal. Manager approval is required "
            "before leave can be taken."
        )
    }
]

question = "How many paid leave days do full-time employees get?"

answer = llm.generate_answer(
    question,
    documents
)

print("\n===== GENERATED ANSWER =====")
print(answer)
