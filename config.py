import os
from dotenv import load_dotenv

load_dotenv()

OPENSEARCH_URL = os.getenv("OPENSEARCH_URL")
OPENSEARCH_INDEX = os.getenv("OPENSEARCH_INDEX")
OPENSEARCH_PIPELINE = os.getenv("OPENSEARCH_PIPELINE")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

if not GROQ_API_KEY or GROQ_API_KEY == "replace_with_your_actual_api_key":
    raise ValueError("Please configure GROQ_API_KEY in your .env file")

print("Configuration loaded successfully")
print("OpenSearch URL:", OPENSEARCH_URL)
print("OpenSearch Index:", OPENSEARCH_INDEX)
print("Groq API key configured:", bool(GROQ_API_KEY))
print("Groq Model:", GROQ_MODEL)
