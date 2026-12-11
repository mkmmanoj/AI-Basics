
import re


class CitationService:

    def validate(self, answer, documents):

        # Recognize both [1] and 【1】
        citation_numbers = re.findall(
            r"[\[【](\d+)[\]】]",
            answer
        )

        citation_numbers = sorted(
            set(int(number) for number in citation_numbers)
        )

        valid_citations = []
        invalid_citations = []

        for number in citation_numbers:

            if 1 <= number <= len(documents):

                document = documents[number - 1]

                valid_citations.append({
                    "citation": number,
                    "document_id": document["id"],
                    "title": document["title"]
                })

            else:
                invalid_citations.append(number)

        # An answer without citations is not considered validated
        has_citations = len(citation_numbers) > 0

        return {
            "valid": (
                has_citations
                and len(invalid_citations) == 0
            ),
            "has_citations": has_citations,
            "valid_citations": valid_citations,
            "invalid_citations": invalid_citations
        }
