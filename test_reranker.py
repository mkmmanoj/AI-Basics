
from services.retrieval_service import RetrievalService
from services.reranker_service import RerankerService


# question = "What security measures are required for company laptops?"
question = "Does Acme Technologies provide free international relocation benefits?"

# Stage 1: Retrieve candidates
retrieval = RetrievalService()

documents = retrieval.retrieve(
    question,
    top_k=3
)

print("\n========== INITIAL RETRIEVAL ==========")

for rank, doc in enumerate(documents, start=1):
    print(
        rank,
        doc["id"],
        "Hybrid score:",
        round(doc["score"], 4)
    )


# Stage 2: Rerank candidates
reranker = RerankerService()

reranked_documents = reranker.rerank(
    question,
    documents
)

print("\n========== AFTER RERANKING ==========")

for rank, doc in enumerate(reranked_documents, start=1):
    print(
        rank,
        doc["id"],
        "Reranker score:",
        round(doc["rerank_score"], 4)
    )
