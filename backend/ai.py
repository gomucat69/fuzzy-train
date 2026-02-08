import os
from openai import OpenAI
from qdrant_client import QdrantClient

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
qdrant = QdrantClient(url=os.getenv("QDRANT_URL"))

def ask_case_ai(case_id: int, question: str):
    results = qdrant.search(
        collection_name=f"case_{case_id}",
        query_vector=[0.1]*1536,
        limit=5
    )
    context = "\n".join([r.payload["text"] for r in results])
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Answer only from case documents."},
            {"role": "user", "content": f"{question}\n\nContext:\n{context}"}
        ]
    )
    return response.choices[0].message.content
