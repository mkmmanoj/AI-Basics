
from sentence_transformers import CrossEncoder


class RerankerService:

    def __init__(self):
        print("Loading reranker model...")

        self.model = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

        print("Reranker service initialized")

    def rerank(self, question, documents):

        if not documents:
            return []

        pairs = [
            (question, doc["content"])
            for doc in documents
        ]

        scores = self.model.predict(pairs)

        reranked_documents = []

        for doc, score in zip(documents, scores):
            updated_doc = doc.copy()
            updated_doc["rerank_score"] = float(score)

            reranked_documents.append(updated_doc)

        reranked_documents.sort(
            key=lambda doc: doc["rerank_score"],
            reverse=True
        )

        return reranked_documents
