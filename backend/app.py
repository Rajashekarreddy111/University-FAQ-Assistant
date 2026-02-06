from fastapi import FastAPI
from pydantic import BaseModel
from backend.rag import search
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

@app.post("/chat")
def chat(query: Query):
    results = search(query.question)

    if not results:
        return {"answer": "Information not found in university documents."}

    context = "\n".join(results)

    return {"answer": f"Based on documents:\n{context}"}
