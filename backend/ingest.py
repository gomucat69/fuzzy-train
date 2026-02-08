from qdrant_client import QdrantClient
from openai import OpenAI
import os

qdrant = QdrantClient(url=os.getenv("QDRANT_URL"))
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ingest_text(case_id: int, text: str):
    embedding = client.embeddings.create(
        model="text-embedding-3-large",
        input=text
    ).data[0].embedding

    qdrant.upsert(
        collection_name=f"case_{case_id}",
        points=[{
            "id": hash(text),
            "vector": embedding,
            "payload": {"text": text}
        }]
    )
