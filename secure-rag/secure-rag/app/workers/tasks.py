from celery import Celery
from app.services.ingestion_service import process_document

celery = Celery(
    "worker",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/1"
)

@celery.task(bind=True)
def ingest_document(self, filename: str):
    process_document(filename)
