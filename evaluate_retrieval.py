
import json

from services.retrieval_service import RetrievalService


# Step 1: Load evaluation questions
with open("evaluation_questions.json", "r") as file:
    evaluation_data = json.load(file)


# Step 2: Initialize retrieval service
retrieval = RetrievalService()


# Step 3: Evaluation counters
total_questions = 0
successful_questions = 0
reciprocal_ranks = []

print("\n========== RAG RETRIEVAL EVALUATION ==========\n")


# Step 4: Evaluate each question
for item in evaluation_data:

    question = item["question"]
    expected_ids = item["expected_doc_ids"]

    print("\nQuestion:", question)
    print("Expected documents:", expected_ids)

    # Retrieve top 3 documents
    results = retrieval.retrieve(question, top_k=3)

    retrieved_ids = [doc["id"] for doc in results]
    print("\nRetrieved document scores:")

    for doc in results:
        print(
            doc["id"],
            "Score:",
            round(doc["score"], 4)
        )
    print("Retrieved documents:", retrieved_ids)

    
    # Handle questions with no expected matching document
    if not expected_ids:
        print("Evaluation: NO MATCH EXPECTED")
        print("Documents returned:", len(retrieved_ids))
        continue

    total_questions += 1

    # Evaluate using the same retrieved ranking
    for k in [1, 3]:

        top_k_ids = retrieved_ids[:k]

        relevant_found = [
            doc_id for doc_id in top_k_ids
            if doc_id in expected_ids
        ]

        recall = len(relevant_found) / len(expected_ids)

        precision = (
            len(relevant_found) / len(top_k_ids)
            if top_k_ids else 0
        )

        print(f"Recall@{k}:", round(recall, 2))
        print(f"Precision@{k}:", round(precision, 2))

    # Calculate reciprocal rank using the full retrieved list
    reciprocal_rank = 0

    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in expected_ids:
            reciprocal_rank = 1 / rank
            break

    reciprocal_ranks.append(reciprocal_rank)

    if reciprocal_rank > 0:
        successful_questions += 1

    print("Reciprocal Rank:", round(reciprocal_rank, 2))


# Step 5: Display aggregate metrics
print("\n========== EVALUATION SUMMARY ==========")

if total_questions > 0:

    average_recall = successful_questions / total_questions
    average_mrr = sum(reciprocal_ranks) / total_questions

    print("Evaluated questions:", total_questions)
    print("Recall@3:", round(average_recall, 2))
    print("MRR:", round(average_mrr, 2))

else:
    print("No questions available for evaluation.")
