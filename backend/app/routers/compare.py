from fastapi import APIRouter
from pydantic import BaseModel
from backend.app.services.llm_service import generate_answer, generate_answer_with_rag
from backend.app.services.logging_service import log_event

router = APIRouter()

class QueryRequest(BaseModel):
    query: str

@router.post("/")
def compare_answers(data: QueryRequest):
    no_rag = generate_answer(data.query)
    with_rag = generate_answer_with_rag(data.query)

    result = {
        "without_rag": no_rag,
        "with_rag": with_rag
    }

    log_event({
        "query": data.query,
        "without_rag": no_rag,
        "with_rag": with_rag
    })

    return result