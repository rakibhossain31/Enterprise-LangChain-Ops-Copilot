from pathlib import Path
from enterprise_langchain_copilot.rag.ingest import load_documents
from enterprise_langchain_copilot.rag.retriever import TfidfRetriever


def test_ingest_and_retrieve_sample_docs():
    docs = load_documents(Path("data/sample_docs"))
    assert len(docs) >= 5
    retriever = TfidfRetriever(docs, k=3)
    results = retriever.invoke("checkout latency payment deployment")
    assert len(results) == 3
    assert any("checkout" in r.page_content.lower() for r in results)
