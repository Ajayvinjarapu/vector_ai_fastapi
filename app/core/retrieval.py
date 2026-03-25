from app.core.embeddings import Embeddings
from app.core.vector_store import VectorStore
from app.config import INDEX_PATH, DATA_PATH
import json

embedder = Embeddings()
store = VectorStore(dim=384)
store.load(INDEX_PATH)

with open(DATA_PATH, "r") as f:
    data = json.load(f)

def search(query):
    query_vector = embedder.encode([query])
    results = store.search(query_vector)
    return data[results[0]]