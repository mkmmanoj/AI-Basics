
from services.retrieval_service import RetrievalService
from services.reranker_service import RerankerService
from services.llm_service import LLMService


retrieval = RetrievalService()
reranker = RerankerService()
llm = LLMService()

question = "How many paid leave days do full-time employees get?"

print("\nQuestion:", question)

documents = retrieval.retrieve(question, top_k=3)
documents = reranker.rerank(question, documents)

print("\nGenerating structured answer...")

result = llm.generate_answer(question, documents)

print("\n========== SUMMARY ==========")
print(result["summary"])

print("\n========== FACTUAL CLAIMS ==========")

for claim in result["claims"]:
    print("\nClaim:", claim["text"])
    print("Citations:", claim["citations"])

print("\n========== SOURCE DOCUMENTS ==========")

for i, doc in enumerate(documents, start=1):
    print(f"[{i}] {doc['id']} - {doc['title']}")
