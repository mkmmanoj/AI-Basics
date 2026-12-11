
import json

from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL


class ClaimVerificationService:

    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

        print("Claim verification service initialized")

    def verify_claim(self, claim, document):

        system_prompt = """
You are an evidence verification system.

Your task is to determine whether a supplied document
supports a specific factual claim.

Use only the supplied document.

Return exactly one of these verdicts:

SUPPORTED:
The document provides sufficient evidence for the claim.

UNSUPPORTED:
The document does not provide sufficient evidence
for the claim.

CONTRADICTED:
The document contains information that conflicts
with the claim.

Do not use outside knowledge.
Do not assume missing information.
Do not treat a related topic as supporting evidence.

Return a JSON object with these fields:
{
    "verdict": "SUPPORTED, UNSUPPORTED, or CONTRADICTED",
    "reason": "Brief explanation"
}
"""

        user_prompt = f"""
CLAIM:
{claim}

SOURCE DOCUMENT:
Title: {document['title']}
Document ID: {document['id']}
Content: {document['content']}

Does this document support the claim?
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            max_completion_tokens=300
        )

        result = json.loads(
            response.choices[0].message.content
        )

        verdict = result.get("verdict", "").upper()

        allowed_verdicts = {
            "SUPPORTED",
            "UNSUPPORTED",
            "CONTRADICTED"
        }

        if verdict not in allowed_verdicts:
            raise ValueError(
                f"Unexpected verification verdict: {verdict}"
            )

        return {
            "claim": claim,
            "document_id": document["id"],
            "verdict": verdict,
            "reason": result.get("reason", "")
        }
