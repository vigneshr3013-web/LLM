from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from langchain_text_splitters import RecursiveCharacterTextSplitter
import numpy as np

print("Loading factsheet...")

with open("factsheet.txt", "r", encoding="utf-8") as f:
    text = f.read()

# -----------------------------
# BETTER CHUNKING (IMPORTANT FIX)
# -----------------------------
splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

chunks = splitter.split_text(text)

print(f"Total chunks created: {len(chunks)}")

# -----------------------------
# TF-IDF MODEL
# -----------------------------
print("Creating TF-IDF model...")

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(chunks)

print("Chatbot ready!")

# -----------------------------
# SMART ANSWER FUNCTION
# -----------------------------
def smart_extract(chunks, indices, query):
    query_words = query.lower().split()

    for idx in indices:
        chunk = chunks[idx]
        lines = chunk.split("\n")

        for line in lines:
            if any(word in line.lower() for word in query_words):
                return line.strip()

    return chunks[indices[0]]  # fallback

# -----------------------------
# CHAT LOOP
# -----------------------------
while True:
    query = input("\nAsk question: ")

    if query.lower() == "exit":
        break

    query_vec = vectorizer.transform([query])

    scores = cosine_similarity(query_vec, tfidf_matrix)[0]

    # Top K retrieval
    top_k = 5
    top_indices = scores.argsort()[-top_k:][::-1]

    print("\nAnswer:")
    answer = smart_extract(chunks, top_indices, query)
    print(answer)