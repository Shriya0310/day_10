
import json
from retrieval.search import BM25Search, DenseSearch
from retrieval.hybrid import reciprocal_rank_fusion


class RAGRetriever:
    def __init__(self, filename="heading_chunks.json"):
        with open(filename, "r", encoding="utf-8") as f:
            self.chunks = json.load(f)

        self.bm25 = BM25Search(self.chunks)
        self.dense = DenseSearch(self.chunks)

    def retrieve(self, question, top_k=5):
        bm25_results = self.bm25.search(question, top_k=20)
        dense_results = self.dense.search(question, top_k=20)

        return reciprocal_rank_fusion(
            bm25_results,
            dense_results,
            top_k=top_k
        )
