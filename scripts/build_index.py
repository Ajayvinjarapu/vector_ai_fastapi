import json
from app.core.embeddings import Embeddings
from app.core.vector_store import VectorStore
from app.config import INDEX_PATH, DATA_PATH

with open(DATA_PATH, "r") as f:
    faqs = json.load(f)
texts = [q for q in faqs]
embedder = Embeddings()
vectors = embedder.encode(texts)
dim = len(vectors[0])
store = VectorStore(dim)
store.add(vectors)
store.save(INDEX_PATH)
print("Index built and saved successfully!")