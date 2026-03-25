from fastapi import FastAPI
from app.core.retrieval import search

app = FastAPI()
@app.get("/")
def home():
    return {"message": "API is running"}
@app.get("/search")
def get_answer(query: str):
    result = search(query)
    return {"query": query, "result": result}