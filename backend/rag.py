import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from backend.config import VECTOR_PATH, DOC_PATH

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []

# ✅ Load documents into memory
def load_documents():
    global documents
    documents = []

    if not os.path.exists(DOC_PATH):
        print("Document folder not found!")
        return

    for file in os.listdir(DOC_PATH):
        path = os.path.join(DOC_PATH, file)

        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                documents.append(f.read())

    print(f"{len(documents)} documents loaded.")

# Load documents when server starts
load_documents()

def embed_text(texts):
    return model.encode(texts)

def save_index(vectors):
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)
    faiss.write_index(index, VECTOR_PATH)

def load_index():
    return faiss.read_index(VECTOR_PATH)

def search(query):
    index = load_index()

    q_vec = embed_text([query])

    distances, indices = index.search(q_vec, 1)

    distance = distances[0][0]
    i = indices[0][0]

    # ✅ relevance threshold (tune if needed)
    THRESHOLD = 1.2

    if distance > THRESHOLD:
        return None

    if 0 <= i < len(documents):
        return documents[i]

    return None
