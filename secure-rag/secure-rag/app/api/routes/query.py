from fastapi import APIRouter
from app.services.rag_service import answer_query

router = APIRouter()

@router.post("/")
def query_rag(question: str):
    answer = answer_query(question)
    return {
        "question": question,
        "answer": answer
    }
