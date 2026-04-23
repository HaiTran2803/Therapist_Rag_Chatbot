from datasets import load_dataset
from sentence_transformers import SentenceTransformer
import faiss, pickle, numpy as np
import os

ds0 = load_dataset("ShenLab/MentalChat16K", split="train")
ds = ds0[0:1000]
texts = ds["input"]
responses = ds["output"]

model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
embeddings = model.encode(texts)
embeddings = np.array(embeddings).astype("float32")

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# định nghĩa path và thông báo nếu đã tồn tại
output_path = "backend/db/vectorstore/index.faiss"
os.makedirs(os.path.dirname(output_path), exist_ok=True)

faiss.write_index(index, "backend/db/vectorstore/index.faiss")

with open("backend/db/vectorstore/data.pkl", "wb") as f:
    pickle.dump({"texts": texts, "responses": responses}, f)