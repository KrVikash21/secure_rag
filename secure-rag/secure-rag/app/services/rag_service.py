from langchain.schema import SystemMessage, HumanMessage
from sentence_transformers import SentenceTransformer

from app.services.llm_client import llm_client
from app.vectorstore.faiss_store import search

embedder = SentenceTransformer("all-MiniLM-L6-v2")

SYSTEM_PROMPT = (
    "You are an internal compliance assistant. "
    "Answer strictly using the provided context. "
    "If the answer is not present, say 'Information not found.'"
)


def answer_query(query: str) -> str:
    q_vector = embedder.encode(query)
    results = search(q_vector, k=5)

    context = "\n".join([r[0]["text"] for r in results])

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=f"Context:\n{context}\n\nQuestion:\n{query}"
        ),
    ]

    return llm_client.generate(messages)
