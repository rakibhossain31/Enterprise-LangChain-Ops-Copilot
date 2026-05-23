from pathlib import Path
from enterprise_langchain_copilot.rag.ingest import load_documents
from enterprise_langchain_copilot.rag.chain import RAGService


def test_rag_service_returns_answer_with_citations():
    docs = load_documents(Path("data/sample_docs"))
    rag = RAGService(docs)
    result = rag.answer("What should we do if a token is exposed?")
    assert "answer" in result
    assert result["citations"]
    assert 0 <= result["confidence"] <= 1
