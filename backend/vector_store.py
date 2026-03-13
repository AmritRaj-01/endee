import faiss
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Artificial Intelligence is a branch of computer science.",
    "Machine learning is a subset of AI.",
    "Python is widely used in data science.",
    "Deep learning uses neural networks."
]

# Create embeddings
vectors = model.encode(documents)

dimension = vectors.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(np.array(vectors))

def search_document(query):
    query_vector = model.encode([query])
    D, I = index.search(np.array(query_vector), k=1)
    return documents[I[0][0]]