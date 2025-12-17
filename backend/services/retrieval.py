import json
import os
import numpy as np
from pathlib import Path
import hashlib

# Set to True to use real OpenAI embeddings, False for mock
USE_OPENAI_EMBEDDINGS = False

if USE_OPENAI_EMBEDDINGS:
    from openai import OpenAI
    from config import settings
    client = OpenAI(api_key=settings.OPENAI_API_KEY)

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_STORE_PATH = str(BASE_DIR / "data" / "vector_store.json")

def get_embedding(text: str) -> list[float]:
    """Get embedding - real or mock based on config."""
    if USE_OPENAI_EMBEDDINGS:
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
    else:
        # Mock embedding: deterministic based on text content
        seed = int(hashlib.md5(text.encode()).hexdigest(), 16) % (2**32)
        np.random.seed(seed)
        embedding = np.random.randn(1536).tolist()
        # Normalize
        norm = np.linalg.norm(embedding)
        return [x / norm for x in embedding]

def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def _load_store() -> dict:
    """Load vector store from JSON file."""
    if os.path.exists(VECTOR_STORE_PATH):
        with open(VECTOR_STORE_PATH, "r") as f:
            return json.load(f)
    return {"documents": []}

def _save_store(store: dict) -> None:
    """Save vector store to JSON file."""
    os.makedirs(os.path.dirname(VECTOR_STORE_PATH), exist_ok=True)
    with open(VECTOR_STORE_PATH, "w") as f:
        json.dump(store, f, indent=2)

def add_documents(documents: list[dict]) -> None:
    """Add documents to the vector store."""
    store = _load_store()
    
    for doc in documents:
        embedding = get_embedding(doc["content"])
        store["documents"].append({
            "id": doc["id"],
            "content": doc["content"],
            "metadata": doc.get("metadata", {}),
            "embedding": embedding
        })
    
    _save_store(store)

def search_documents(query: str, n_results: int = 3) -> list[dict]:
    """Search for relevant documents using semantic similarity."""
    store = _load_store()
    
    if not store["documents"]:
        return []
    
    query_embedding = get_embedding(query)
    
    results = []
    for doc in store["documents"]:
        score = cosine_similarity(query_embedding, doc["embedding"])
        results.append({
            "id": doc["id"],
            "content": doc["content"],
            "metadata": doc["metadata"],
            "score": float(score)
        })
    
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:n_results]

def get_document_count() -> int:
    """Return total number of documents in the store."""
    store = _load_store()
    return len(store["documents"])
