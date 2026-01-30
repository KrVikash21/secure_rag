from sentence_transformers import SentenceTransformer
from app.vectorstore.faiss_store import add_embeddings

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_chunks(doc_id, chunks):
    vectors = model.encode(chunks)
    metas = [{"doc_id": doc_id, "text": c} for c in chunks]
    add_embeddings(vectors, metas)
