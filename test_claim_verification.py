
from services.claim_verification_service import (
    ClaimVerificationService
)


verifier = ClaimVerificationService()


claim = (
    "Full-time employees receive "
    "20 paid leave days annually."
)


leave_document = {
    "id": "leave-001",
    "title": "Annual Leave Policy",
    "content": (
        "All full-time employees at Acme Technologies "
        "receive 20 paid leave days annually. "
        "Employees must submit leave requests through "
        "the HR portal. Manager approval is required."
    )
}


travel_document = {
    "id": "travel-001",
    "title": "Travel Reimbursement Policy",
    "content": (
        "Employees traveling for approved business "
        "purposes can claim reimbursement for airfare, "
        "hotel accommodation and meals. Expense reports "
        "must be submitted within 15 days after "
        "completing the trip. Manager approval is required."
    )
}

contradictory_document = {
    "id": "leave-old-001",
    "title": "Annual Leave Policy - Older Version",
    "content": (
        "All full-time employees at Acme Technologies "
        "receive 15 paid leave days annually."
    )
}


print("\n========== TEST 1: CORRECT SOURCE ==========")

result1 = verifier.verify_claim(
    claim,
    leave_document
)

print(result1)


print("\n========== TEST 2: WRONG SOURCE ==========")

result2 = verifier.verify_claim(
    claim,
    travel_document
)

print(result2)

print("\n========== TEST 3: CONTRADICTORY SOURCE ==========")

result3 = verifier.verify_claim(
    claim,
    contradictory_document
)

print(result3)