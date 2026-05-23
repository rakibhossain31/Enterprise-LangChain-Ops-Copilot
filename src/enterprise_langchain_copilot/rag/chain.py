from __future__ import annotations
import time
from typing import Any, Dict, List
from enterprise_langchain_copilot.langchain_compat import ChatPromptTemplate, StrOutputParser, RunnableLambda, LANGCHAIN_AVAILABLE
from enterprise_langchain_copilot.llm.local_llm import local_grounded_generation
from enterprise_langchain_copilot.rag.citations import build_citations, format_docs_for_prompt
from enterprise_langchain_copilot.rag.retriever import TfidfRetriever
from enterprise_langchain_copilot.langchain_compat import Document

RAG_TEMPLATE = """
You are an enterprise operations copilot.
Use only the retrieved context to answer the question.
If the context is not enough, say so clearly.

Question:
{question}

Retrieved context:
{context}

Answer with:
1. Grounded answer
2. Evidence summary
3. Recommended next step
4. Confidence note
"""

class RAGService:
    def __init__(self, documents: List[Document], top_k: int = 5):
        self.documents = documents
        self.retriever = TfidfRetriever(documents, k=top_k)
        self.prompt = ChatPromptTemplate.from_template(RAG_TEMPLATE)
        self.parser = StrOutputParser()

    def _invoke_generation(self, question: str, context: str) -> str:
        # This uses LangChain prompt objects, then a deterministic local generator.
        prompt_value = self.prompt.format_prompt(question=question, context=context)
        _ = prompt_value.to_string() if hasattr(prompt_value, "to_string") else str(prompt_value)
        generated = local_grounded_generation(question, context)
        return self.parser.invoke(generated) if hasattr(self.parser, "invoke") else str(generated)

    def answer(self, question: str, top_k: int | None = None) -> Dict[str, Any]:
        started = time.perf_counter()
        if top_k:
            self.retriever.k = top_k
        docs = self.retriever.invoke(question)
        context = format_docs_for_prompt(docs)
        answer = self._invoke_generation(question, context)
        citations = build_citations(docs)
        max_score = max([c["score"] for c in citations], default=0.0)
        confidence = round(min(0.95, 0.35 + max_score), 3)
        latency_ms = round((time.perf_counter() - started) * 1000, 2)
        return {
            "question": question,
            "answer": answer,
            "citations": citations,
            "confidence": confidence,
            "latency_ms": latency_ms,
            "langchain_used": LANGCHAIN_AVAILABLE,
        }
