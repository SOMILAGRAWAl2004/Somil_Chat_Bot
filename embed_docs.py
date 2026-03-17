import os
import uuid
from qdrant_client import QdrantClient
from openai import OpenAI
from config import *

client = OpenAI(api_key=OPENAI_API_KEY)

qdrant = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

qdrant.recreate_collection(
    collection_name=COLLECTION_NAME,
    vectors_config={"size":1536, "distance":"Cosine"}
)


def embed(text):

    emb = client.embeddings.create(
        model=EMBED_MODEL,
        input=text
    )

    return emb.data[0].embedding


for file in os.listdir("data"):

    with open(f"data/{file}", "r", encoding="utf-8") as f:
        text = f.read()

    vector = embed(text)

    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            {
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {"text": text}
            }
        ]
    )

print("Documents embedded successfully")