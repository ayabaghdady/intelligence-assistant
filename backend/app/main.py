from fastapi import FastAPI
from backend.app.routers.ask import router as ask_router
from backend.app.routers.search import router as search_router
from backend.app.routers.compare import router as compare_router
app = FastAPI(title="Intelligence Assistant")

app.include_router(ask_router, prefix="/ask", tags=["Ask"])
app.include_router(compare_router, prefix="/compare", tags=["Compare"])
@app.get("/")
def root():
    return {"message": "API is running"}
app.include_router(search_router, prefix="/search", tags=["Search"])