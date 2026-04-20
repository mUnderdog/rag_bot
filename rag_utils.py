from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("data.txt", "r") as f:
    documents = [line.strip() for line in f.readlines() if line.strip()]

if not documents:
    documents = ["No data found in data.txt."]

doc_embeddings = model.encode(documents)

# Ensure embeddings are 2D
if len(doc_embeddings.shape) == 1:
    doc_embeddings = doc_embeddings.reshape(1, -1)

index = faiss.IndexFlatL2(doc_embeddings.shape[1])
index.add(np.array(doc_embeddings))

def retrieve(query):
    query_embedding = model.encode([query])
    distances, indices = index.search(query_embedding, k=3)

    results = [documents[i] for i in indices[0]]
    return " ".join(results)