
import requests
from datetime import date
from sentence_transformers import SentenceTransformer

from config import (
    OPENSEARCH_URL,
    OPENSEARCH_INDEX,
    OPENSEARCH_PIPELINE
)


class RetrievalService:

    def __init__(self):
        print("Loading embedding model...")

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.opensearch_url = OPENSEARCH_URL
        self.index_name = OPENSEARCH_INDEX
        self.pipeline_name = OPENSEARCH_PIPELINE

        print("Retrieval service initialized")

    def retrieve(self, question, top_k=3, as_of_date=None):

        # Step 1: Determine the date for policy applicability
        if as_of_date is None:
            as_of_date = date.today().isoformat()
        else:
            as_of_date = date.fromisoformat(as_of_date).isoformat()

        print("Retrieving policies effective on:", as_of_date)

        # Step 2: Convert question into embedding
        query_embedding = self.model.encode(
            question,
            normalize_embeddings=True
        ).tolist()

        # Step 3: Build effective-date filter
        date_filter = {
            "bool": {
                "filter": [
                    {
                        "range": {
                            "effective_from": {
                                "lte": as_of_date
                            }
                        }
                    },
                    {
                        "bool": {
                            "should": [
                                {
                                    "range": {
                                        "effective_to": {
                                            "gte": as_of_date
                                        }
                                    }
                                },
                                {
                                    "bool": {
                                        "must_not": [
                                            {
                                                "exists": {
                                                    "field": "effective_to"
                                                }
                                            }
                                        ]
                                    }
                                }
                            ],
                            "minimum_should_match": 1
                        }
                    },
                    {
                        "terms": {
                            "status": ["active", "superseded"]
                        }
                    }
                ]
            }
        }

        # Step 4: Construct hybrid search query
        search_query = {
            "size": top_k,
            "_source": {
                "excludes": ["embedding"]
            },
            "query": {
                "hybrid": {
                    "queries": [
                        {
                            "bool": {
                                "must": [
                                    {
                                        "match": {
                                            "content": {
                                                "query": question
                                            }
                                        }
                                    }
                                ],
                                "filter": date_filter
                            }
                        },
                        {
                            "knn": {
                                "embedding": {
                                    "vector": query_embedding,
                                    "k": top_k,
                                    "filter": date_filter
                                }
                            }
                        }
                    ]
                }
            }
        }

        # Step 5: Execute search
        response = requests.post(
            f"{self.opensearch_url}/{self.index_name}/_search",
            params={
                "search_pipeline": self.pipeline_name
            },
            json=search_query,
            timeout=30
        )

        response.raise_for_status()

        results = response.json()

        # Step 6: Extract useful document information
        documents = []

        for hit in results["hits"]["hits"]:

            source = hit["_source"]

            documents.append({
                "id": source["id"],
                "title": source["title"],
                "department": source["department"],
                "effective_date": source["effective_date"],
                "effective_from": source["effective_from"],
                "effective_to": source.get("effective_to"),
                "version": source["version"],
                "status": source["status"],
                "content": source["content"],
                "score": hit["_score"]
            })

        return documents
