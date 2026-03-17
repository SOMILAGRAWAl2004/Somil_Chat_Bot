from qdrant_client import QdrantClient, models
from openai import OpenAI
from config import *
import os

api_key = OPENAI_API_KEY
if not api_key:
    api_key = "dummy_key_for_startup"

client = OpenAI(api_key=api_key)

qdrant_url = QDRANT_URL
qdrant_api = QDRANT_API_KEY

if qdrant_url:
    qdrant = QdrantClient(
        url=qdrant_url,
        api_key=qdrant_api
    )
else:
    qdrant = QdrantClient(location=":memory:")


def retrieve_context(query):

    embedding = client.embeddings.create(
        model=EMBED_MODEL,
        input=query
    )

    vector = embedding.data[0].embedding

    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=3
    )

    docs = []

    for r in results.points:
        docs.append(r.payload["text"])

    return "\n\n".join(docs)