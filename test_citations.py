
from services.citation_service import CitationService


documents = [
    {
        "id": "leave-001",
        "title": "Annual Leave Policy"
    },
    {
        "id": "travel-001",
        "title": "Travel Reimbursement Policy"
    },
    {
        "id": "it-001",
        "title": "Company Laptop Usage Policy"
    }
]


validator = CitationService()


# Test 1: Valid citation
answer1 = "Employees receive 20 paid leave days [1]."

# Test 2: Invalid citation
answer2 = "Employees receive 20 paid leave days [4]."

# Test 3: Multiple citations
answer3 = "Employees receive 20 leave days [1] and travel claims require 15 days [2]."

# Test 4: Valid document number, but wrong source
answer4 = "Full-time employees receive 20 paid leave days [2]."

for answer in [answer1, answer2, answer3, answer4]:

    result = validator.validate(
        answer,
        documents
    )

    print("\nAnswer:", answer)
    print("Validation:", result)
