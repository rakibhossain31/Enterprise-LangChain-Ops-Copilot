from pathlib import Path
from enterprise_langchain_copilot.rag.ingest import load_documents
from enterprise_langchain_copilot.rag.chain import RAGService
from enterprise_langchain_copilot.agents.workflow import TriageWorkflow


def test_triage_workflow_payment_ticket():
    docs = load_documents(Path("data/sample_docs"))
    workflow = TriageWorkflow(RAGService(docs))
    result = workflow.run("Payment failures", "Checkout payment authorization errors increased", "high", "high", "enterprise")
    assert result["category"] == "payments"
    assert result["severity"] in {"SEV-1", "SEV-2"}
    assert result["evidence"]
