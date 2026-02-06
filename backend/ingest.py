import os
import numpy as np
from backend.config import DOC_PATH
from backend.rag import embed_text, save_index, documents

def load_docs():
    texts = []
    for file in os.listdir(DOC_PATH):
        path = os.path.join(DOC_PATH, file)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
            texts.append(text)
    return texts

if __name__ == "__main__":
    docs = load_docs()

    documents.extend(docs)

    vectors = embed_text(docs)
    vectors = np.array(vectors)

    save_index(vectors)

    print("Documents indexed successfully!")
