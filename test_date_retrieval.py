
from services.retrieval_service import RetrievalService

retrieval = RetrievalService()

question = "How many paid leave days do full-time employees receive?"

print("\n===== CURRENT POLICY =====")
current_docs = retrieval.retrieve(
    question,
    top_k=3
)

for doc in current_docs:
    print(
        doc["id"],
        "| Version:", doc["version"],
        "| Leave policy:", doc["content"]
    )

print("\n===== HISTORICAL POLICY: JUNE 2025 =====")
historical_docs = retrieval.retrieve(
    question,
    top_k=3,
    as_of_date="2025-06-01"
)

for doc in historical_docs:
    print(
        doc["id"],
        "| Version:", doc["version"],
        "| Leave policy:", doc["content"]
    )
