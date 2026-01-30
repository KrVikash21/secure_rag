import pdfplumber
from app.services.embedding_service import embed_chunks

CHUNK_SIZE = 500
OVERLAP = 50

def process_document(filename: str):
    text = ""
    with pdfplumber.open(f"/tmp/{filename}") as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    chunks = []
    for i in range(0, len(text), CHUNK_SIZE - OVERLAP):
        chunks.append(text[i:i + CHUNK_SIZE])

    embed_chunks(filename, chunks)
