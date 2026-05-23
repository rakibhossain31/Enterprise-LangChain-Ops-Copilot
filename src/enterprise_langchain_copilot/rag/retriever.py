from __future__ import annotations
from typing import List
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from enterprise_langchain_copilot.langchain_compat import Document

class TfidfRetriever:
    """Small retriever compatible with the LangChain retriever idea.

    It exposes `invoke(query)` like LangChain runnables/retrievers. This keeps the
    project lightweight while still using LangChain document/prompt/chain concepts.
    """
    def __init__(self, documents: List[Document], k: int = 5):
        self.documents = documents
        self.k = k
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        texts = [d.page_content for d in documents] or [""]
        self.matrix = self.vectorizer.fit_transform(texts)

    def invoke(self, query: str) -> List[Document]:
        if not self.documents:
            return []
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).ravel()
        order = np.argsort(scores)[::-1][: self.k]
        results: List[Document] = []
        for idx in order:
            doc = self.documents[int(idx)]
            metadata = dict(doc.metadata)
            metadata["score"] = float(scores[int(idx)])
            results.append(Document(page_content=doc.page_content, metadata=metadata))
        return results

    def similarity_score(self, query: str) -> float:
        docs = self.invoke(query)
        if not docs:
            return 0.0
        return float(max(d.metadata.get("score", 0.0) for d in docs))
