import faiss
import pickle
import numpy as np
from backend.config import model_ai
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(f"{model_ai}")
index = faiss.read_index("backend/db/vectorstore/index.faiss")

with open("backend/db/vectorstore/data.pkl", "rb") as f:
    data = pickle.load(f)

texts = data["texts"]
responses = data["responses"]

def retrieve(query, k=5):
    emb = model.encode([query]).astype("float32")
    D, I = index.search(emb, k)
    return [(texts[i], responses[i]) for i in I[0]]

