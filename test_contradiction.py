
from services.claim_verification_service import ClaimVerificationService

verifier = ClaimVerificationService()

claim = "Full-time employees receive 20 paid leave days annually."

older_policy = {
    "id": "leave-old-001",
    "title": "Annual Leave Policy - Older Version",
    "department": "HR",
    "effective_date": "2025-01-01",
    "content": (
        "All full-time employees at Acme Technologies "
        "receive 15 paid leave days annually."
    )
}

print("\n========== CONTRADICTION TEST ==========")

result = verifier.verify_claim(claim, older_policy)

print("\nClaim:", result["claim"])
print("Document:", result["document_id"])
print("Verdict:", result["verdict"])
print("Reason:", result["reason"])
