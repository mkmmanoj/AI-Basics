
from services.retrieval_service import RetrievalService

retrieval = RetrievalService()

question = "How much vacation time do employees get?"

print("\nQuestion:", question)

documents = retrieval.retrieve(question)

print("\n===== RETRIEVED DOCUMENTS =====")

for doc in documents:

    print("\nTitle:", doc["title"])
    print("Department:", doc["department"])
    print("Document ID:", doc["id"])
    print("Score:", round(doc["score"], 4))
    print("Content:", doc["content"])
