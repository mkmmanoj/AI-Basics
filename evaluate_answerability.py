
import json

from services.retrieval_service import RetrievalService
from services.reranker_service import RerankerService


# Load evaluation questions
with open("evaluation_questions.json", "r") as file:
    questions = json.load(file)


# Initialize services
retrieval = RetrievalService()
reranker = RerankerService()


print("\n========== ANSWERABILITY EXPERIMENT ==========")

for item in questions:

    question = item["question"]
    expected_doc_ids = item["expected_doc_ids"]

    # Retrieve candidate documents
    documents = retrieval.retrieve(
        question,
        top_k=3
    )

    # Rerank candidates
    reranked = reranker.rerank(
        question,
        documents
    )

    print("\nQuestion:", question)
    print("Expected document IDs:", expected_doc_ids)

    if reranked:
        best = reranked[0]

        print("Top document:", best["id"])
        print("Top reranker score:", round(best["rerank_score"], 4))
        print("All reranker scores:")

        for doc in reranked:
            print(
                " ",
                doc["id"],
                round(doc["rerank_score"], 4)
            )
    else:
        print("No documents retrieved")
