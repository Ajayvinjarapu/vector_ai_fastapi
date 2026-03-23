from app.core.embeddings import Embeddings
from app.core.vector_store import VectorStore
import json
with open("data/faqs.json", "r") as f:
    data = json.load(f)
embedder = Embeddings()
vectors = embedder.encode(data)
vector_db = VectorStore(dim=len(vectors[0]))
vector_db.add(vectors)
query = "What is AI?"
query_vector = embedder.encode([query])
results = vector_db.search(query_vector)
print("Top result index:", results)
print("Answer:", data[results[0]])