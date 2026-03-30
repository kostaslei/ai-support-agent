from fastapi import APIRouter, File, UploadFile
from services.retrieval import retrieve
from services.llm import generate_answer


router = APIRouter()

@router.post("/ask")
def ask(question: str):
    chunks = retrieve(question, top_k=5)

    answer = generate_answer(question, chunks)

    return {
    "question": question,
    "answer": answer,
    "sources": [
        {"preview": c[:120]} for c in chunks
    ]
}