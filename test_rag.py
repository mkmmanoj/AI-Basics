
from services.rag_service import RAGService


rag = RAGService()

questions = [
    "How many paid leave days do full-time employees get?",
    "How soon must employees submit travel expense reports?",
    "What security measures are required for company laptops?"
]

for question in questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    result = rag.ask(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nANSWERABLE:", result["answerable"])
    
    print("\nCITATION VALIDATION:")
    print(result["citation_validation"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(
            source["id"],
            source["title"],
            "Reranker score:",
            round(source["rerank_score"], 4)
        )
