import faiss
import numpy as np

index = faiss.IndexFlatL2(768)
metadata = []

def add_embeddings(vectors, metas):
    index.add(np.array(vectors).astype("float32"))
    metadata.extend(metas)

def search(query_vector, k=5):
    distances, indices = index.search(
        np.array([query_vector]).astype("float32"), k
    )
    return [(metadata[i], distances[0][idx]) for idx, i in enumerate(indices[0])]
