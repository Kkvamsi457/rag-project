from services.embedding_service import get_embedding
from services.vector_store import VectorStore
import json
from utils.chunking import chunk_text

vector_store = VectorStore()

def load_documents():
    with open("docs.json", "r") as f:
        docs = json.load(f)

    for doc in docs:
        chunks = chunk_text(doc["content"])
        for chunk in chunks:
            embedding = get_embedding(chunk)
            vector_store.add(embedding, chunk)

def retrieve(query):
    query_embedding = get_embedding(query)
    results = vector_store.search(query_embedding)

    filtered = [r for r in results if r["score"] > 0.5]

    return filtered