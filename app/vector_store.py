# FAISS + Embeddings (Persistent Version)

import os
import faiss
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

# ---------------- ENV ----------------
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------- CONFIG ----------------
dimension = 1536
INDEX_FILE = "faiss_index.index"
CHUNKS_FILE = "chunks.npy"

# ---------------- INITIALIZE ----------------
index = faiss.IndexFlatL2(dimension)
stored_chunks = []

# ---------------- LOAD IF EXISTS ----------------
if os.path.exists(INDEX_FILE):
    print("✅ Loading existing FAISS index...")
    index = faiss.read_index(INDEX_FILE)

if os.path.exists(CHUNKS_FILE):
    print("✅ Loading stored chunks...")
    stored_chunks = list(np.load(CHUNKS_FILE, allow_pickle=True))


# ---------------- CHUNKING ----------------
def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


# ---------------- CREATE EMBEDDINGS ----------------
def create_embeddings(chunks):
    global stored_chunks, index

    for chunk in chunks:
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=chunk
        )

        embedding = response.data[0].embedding
        vector = np.array([embedding]).astype("float32")

        index.add(vector)
        stored_chunks.append(chunk)

    # ---- SAVE TO DISK ----
    faiss.write_index(index, INDEX_FILE)
    np.save(CHUNKS_FILE, stored_chunks)

    print("✅ Index saved successfully.")


# ---------------- RETRIEVE ----------------
def retrieve_chunks(query, k=3):
    if index.ntotal == 0:
        raise ValueError(" No documents indexed. Please upload a PDF first.")

    query_embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    ).data[0].embedding

    query_vector = np.array([query_embedding]).astype("float32")

    D, I = index.search(query_vector, k)

    results = []
    for i in I[0]:
        if i < len(stored_chunks):
            results.append(stored_chunks[i])

    return results