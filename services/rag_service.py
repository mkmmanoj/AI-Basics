
from services.retrieval_service import RetrievalService
from services.reranker_service import RerankerService
from services.llm_service import LLMService
from services.claim_verification_service import ClaimVerificationService


class RAGService:

    def __init__(self):
        print("Initializing RAG service...")

        self.retrieval = RetrievalService()
        self.reranker = RerankerService()
        self.llm = LLMService()
        self.claim_verifier = ClaimVerificationService()

        self.answerability_threshold = 0.0

        print("RAG service ready")

    def ask(self, question, as_of_date=None):

        print("\nRetrieving relevant documents...")

        documents = self.retrieval.retrieve(question, top_k=3, as_of_date=as_of_date)
        print("Documents retrieved:", len(documents))

        reranked_documents = self.reranker.rerank(
            question, documents
        )

        if not reranked_documents:
            return {
                "question": question,
                "answer": "I couldn't find supporting information in the available company documents.",
                "claims": [],
                "sources": [],
                "answerable": False
            }

        best_score = reranked_documents[0]["rerank_score"]
        print("Best reranker score:", round(best_score, 4))

        if best_score <= self.answerability_threshold:
            print("Answerability check: REJECTED")

            return {
                "question": question,
                "answer": "I couldn't find sufficient supporting information in the available company documents.",
                "claims": [],
                "sources": [],
                "answerable": False
            }

        print("Answerability check: ACCEPTED")

        selected_documents = reranked_documents[:3]

        print("\nGenerating structured answer...")

        generated = self.llm.generate_answer(
            question, selected_documents
        )

        verified_claims = []

        for claim_data in generated["claims"]:

            claim_text = claim_data["text"]
            citation_numbers = claim_data["citations"]

            claim_result = {
                "text": claim_text,
                "citations": citation_numbers,
                "verification_results": [],
                "verdict": "UNSUPPORTED"
            }

            # Validate citation numbers before accessing documents.
            if (
                not isinstance(citation_numbers, list)
                or not citation_numbers
                or any(
                    not isinstance(number, int)
                    or isinstance(number, bool)
                    or number < 1
                    or number > len(selected_documents)
                    for number in citation_numbers
                )
            ):
                claim_result["verdict"] = "INVALID_CITATION"
                verified_claims.append(claim_result)
                continue

            # Verify the claim against every cited document.
            for number in citation_numbers:

                document = selected_documents[number - 1]

                verification = self.claim_verifier.verify_claim(
                    claim_text, document
                )

                claim_result["verification_results"].append(
                    verification
                )

            verdicts = {
                result["verdict"]
                for result in claim_result["verification_results"]
            }

            if "CONTRADICTED" in verdicts:
                claim_result["verdict"] = "CONTRADICTED"

            elif "SUPPORTED" in verdicts:
                claim_result["verdict"] = "SUPPORTED"

            else:
                claim_result["verdict"] = "UNSUPPORTED"

            verified_claims.append(claim_result)

        # Only supported claims are included in the final answer.
        supported_claims = [
            claim for claim in verified_claims
            if claim["verdict"] == "SUPPORTED"
        ]

        if supported_claims:
            answer = " ".join(
                claim["text"] for claim in supported_claims
            )
        else:
            answer = (
                "I couldn't verify a sufficiently supported answer "
                "from the available company documents."
            )

        sources = []

        for i, doc in enumerate(selected_documents, start=1):
            sources.append({
                "number": i,
                "id": doc["id"],
                "title": doc["title"],
                "department": doc["department"],
                "effective_date": doc["effective_date"],
                "effective_from": doc["effective_from"],
                "effective_to": doc.get("effective_to"),
                "version": doc["version"],
                "status": doc["status"],
                "rerank_score": doc["rerank_score"]
            })

        print("\nClaim verification complete.")
        print("Supported claims:", len(supported_claims))
        print(
            "Flagged claims:",
            len(verified_claims) - len(supported_claims)
        )

        return {
            "question": question,
            "answer": answer,
            "claims": verified_claims,
            "sources": sources,
            "answerable": len(supported_claims) > 0,
            "generated_summary": generated["summary"]
        }
