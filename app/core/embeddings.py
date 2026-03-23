from sentence_transformers import SentenceTransformer
from app.config import MODEL_NAME
class Embeddings:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)

    def encode(self, texts):
        return self.model.encode(texts)