# Intelligence Assistant

Intelligence Assistant is a customer support AI system that combines Retrieval-Augmented Generation (RAG) and ML for support ticket analysis

## Features

-  Search similar past tickets using a vector database
- Compare answers with RAG vs without RAG
- Predict ticket priority using ML models
- Analyze model performance using graphs and notebook experiments

## Project Structure

- `backend/` FastAPI backend
- `dataset/` source dataset
- `notebook.ipynb` analysis, EDA, ML comparison
- `docker-compose.yml` container orchestration
- `.env.example` environment variables template

## Run Locally

1. Create virtual environment
2. Install requirements
3. Add `.env`
4. Build vector database
5. Run server

## Commands

```bash
python backend/build_db.py
python -m uvicorn backend.app.main:app --reload