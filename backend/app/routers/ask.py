from fastapi import APIRouter
from backend.app.schemas import AskRequest
from backend.app.services.llm_service import generate_answer

router = APIRouter()

@router.post("/")
def ask_llm(data: AskRequest):
    answer = generate_answer(data.query)
    return {"answer": answer}