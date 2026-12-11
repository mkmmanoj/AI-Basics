
import json

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL


class LLMService:

    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

        print("LLM service initialized")
        print("Model:", self.model)

    def generate_answer(self, question, documents):

        if not documents:
            return {
                "summary": "I couldn't find relevant information in the available company documents.",
                "claims": []
            }

        context_parts = []

        for i, doc in enumerate(documents, start=1):
            context_parts.append(
                f"""
SOURCE [{i}]
Document ID: {doc['id']}
Title: {doc['title']}
Department: {doc['department']}
Effective Date: {doc['effective_date']}
Content: {doc['content']}
"""
            )

        context = "\n".join(context_parts)

        system_prompt = """
You are the Acme Technologies Knowledge Assistant.

Answer employee questions using only the supplied company documents.

Your task is to extract factual claims and identify their supporting sources.

Rules:
1. Use only information explicitly supported by the supplied documents.
2. Do not invent company policies or facts.
3. Each factual claim must include the numbers of the source documents that support it.
4. Use only source numbers that appear in the supplied context.
5. If a claim cannot be supported, do not include it as a factual claim.
6. If the documents do not contain the answer, return an empty claims array.
7. Keep claims clear and concise.
8. Return valid JSON with exactly these fields:

{
    "summary": "A concise answer based on the supported claims.",
    "claims": [
        {
            "text": "A single factual claim.",
            "citations": [1]
        }
    ]
}

Return JSON only. Do not include Markdown code fences.
"""

        user_prompt = f"""
COMPANY DOCUMENT CONTEXT:

{context}

EMPLOYEE QUESTION:

{question}

Extract the supported factual claims and their source references.
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            max_completion_tokens=700
        )

        response_text = response.choices[0].message.content

        result = json.loads(response_text)

        if not isinstance(result.get("claims"), list):
            raise ValueError("LLM response must contain a claims list")

        if not isinstance(result.get("summary"), str):
            raise ValueError("LLM response must contain a summary string")

        return result
