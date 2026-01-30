from fastapi import FastAPI
from app.api.routes import documents, query
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(title="Secure RAG Assistant")

app.include_router(documents.router, prefix="/documents")
app.include_router(query.router, prefix="/query")
