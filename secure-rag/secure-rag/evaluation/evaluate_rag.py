from sentence_transformers import SentenceTransformer, util
from app.services.rag_service import answer_query

embedder = SentenceTransformer("all-MiniLM-L6-v2")

GROUND_TRUTH = [
    {
        "question": "What is the data retention policy?",
        "expected": "Data is retained for 7 years"
    },
    {
        "question": "Who approves audit access?",
        "expected": "Compliance team"
    }
]

def evaluate():
    scores = []

    for case in GROUND_TRUTH:
        response = answer_query(case["question"])
        emb1 = embedder.encode(response, convert_to_tensor=True)
        emb2 = embedder.encode(case["expected"], convert_to_tensor=True)

        similarity = util.cos_sim(emb1, emb2).item()
        scores.append(similarity)

        print(f"Q: {case['question']}")
        print(f"Score: {similarity:.3f}\n")

    avg = sum(scores) / len(scores)
    print(f"Average relevance score: {avg:.3f}")

if __name__ == "__main__":
    evaluate()
