from fastapi import APIRouter
from pydantic import BaseModel
from backend.app.services.rag_service import search

router = APIRouter()

class SearchRequest(BaseModel):
    query: str

@router.post("/")
def search_api(data: SearchRequest):
    results = search(data.query)
    return {"results": results}