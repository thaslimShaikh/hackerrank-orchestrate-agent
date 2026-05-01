import os
import numpy as np
from pathlib import Path
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer


class SimpleRetriever:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.documents = []
        self.texts = []
        self.bm25 = None
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = None

        print("🔍 Loading documents...")
        self.load_documents()
        print("⚙️ Building BM25...")
        self.build_bm25()
        print("🧠 Building embeddings (first time slow)...")
        self.build_embeddings()

    def load_documents(self):
        files = list(Path(self.data_dir).rglob("*.md"))
        for f in files:
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
                self.documents.append(text)
                self.texts.append(text)
            except:
                continue
        print(f"Loaded {len(self.documents)} documents")

    def build_bm25(self):
        tokenized = [doc.lower().split() for doc in self.texts]
        self.bm25 = BM25Okapi(tokenized)

    def build_embeddings(self):
        self.embeddings = self.embedder.encode(
            self.texts,
            show_progress_bar=True
        )

    def retrieve(self, query, top_k=5):
        tokens = query.lower().split()
        bm25_scores = self.bm25.get_scores(tokens)

        query_emb = self.embedder.encode([query])[0]
        sim_scores = np.dot(self.embeddings, query_emb)

        combined = bm25_scores + sim_scores
        top_indices = np.argsort(combined)[::-1][:top_k]

        return [self.documents[i] for i in top_indices]

    def get_confidence(self, query):
        tokens = query.lower().split()
        scores = self.bm25.get_scores(tokens)
        return float(max(scores)) if len(scores) else 0.0