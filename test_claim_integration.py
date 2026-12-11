
from services.rag_service import RAGService

rag = RAGService()

#question = "How many paid leave days do full-time employees get?"
question = "Does Acme Technologies provide free international relocation benefits?"

result = rag.ask(question)

print("\n========== QUESTION ==========")
print(result["question"])

print("\n========== FINAL ANSWER ==========")
print(result["answer"])

print("\n========== CLAIM VERIFICATION ==========")

for claim in result["claims"]:

    print("\nClaim:", claim["text"])
    print("Citations:", claim["citations"])
    print("Final verdict:", claim["verdict"])

    for verification in claim["verification_results"]:
        print("  Document:", verification["document_id"])
        print("  Verdict:", verification["verdict"])
        print("  Reason:", verification["reason"])

print("\n========== SOURCES ==========")

for source in result["sources"]:
    print(
        f"[{source['number']}] "
        f"{source['id']} - {source['title']}"
    )

print("\n========== PIPELINE STATUS ==========")
print("Answerable:", result["answerable"])
