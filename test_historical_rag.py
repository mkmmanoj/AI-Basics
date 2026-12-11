from services.rag_service import RAGService

rag = RAGService()

question = "How many paid leave days do full-time employees receive?"

print("\n========== CURRENT POLICY ==========")

current_result = rag.ask(question)

print("\nAnswer:", current_result["answer"])
print("Sources:", current_result["sources"])

print("\n========== HISTORICAL POLICY ==========")

historical_result = rag.ask(
    question,
    as_of_date="2025-06-01"
)

print("\nAnswer:", historical_result["answer"])
print("Sources:", historical_result["sources"])