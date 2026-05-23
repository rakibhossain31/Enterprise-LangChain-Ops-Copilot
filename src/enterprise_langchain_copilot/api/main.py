from __future__ import annotations
from pathlib import Path
from fastapi import FastAPI
from enterprise_langchain_copilot.config import get_settings
from enterprise_langchain_copilot.paths import DATA_DIR
from enterprise_langchain_copilot.rag.ingest import ingest, load_saved_documents
from enterprise_langchain_copilot.rag.chain import RAGService
from enterprise_langchain_copilot.agents.workflow import TriageWorkflow
from enterprise_langchain_copilot.storage import EventStore
from enterprise_langchain_copilot.schemas import AskRequest, AskResponse, TriageRequest, TriageResponse, FeedbackRequest, FeedbackResponse

settings = get_settings()
store = EventStore(settings.database_path)

def _ensure_index():
    docs = load_saved_documents(settings.index_dir)
    if not docs:
        sample_dir = DATA_DIR / "sample_docs"
        if sample_dir.exists():
            docs = ingest(sample_dir, settings.index_dir)
    return docs

documents = _ensure_index()
rag_service = RAGService(documents, top_k=settings.top_k)
triage_workflow = TriageWorkflow(rag_service)

app = FastAPI(title=settings.app_name, version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "documents_indexed": len(documents), "database_path": str(settings.database_path)}

@app.post("/ingest/sample")
def ingest_sample():
    global documents, rag_service, triage_workflow
    documents = ingest(DATA_DIR / "sample_docs", settings.index_dir)
    rag_service = RAGService(documents, top_k=settings.top_k)
    triage_workflow = TriageWorkflow(rag_service)
    return {"status": "indexed", "documents": len(documents)}

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    result = rag_service.answer(req.question, top_k=req.top_k)
    event_id = store.log_ask(req.user_id, req.session_id, req.question, result["answer"], result["confidence"], result["latency_ms"], result["citations"])
    result["event_id"] = event_id
    return result

@app.post("/triage", response_model=TriageResponse)
def triage(req: TriageRequest):
    result = triage_workflow.run(req.title, req.description, req.impact, req.urgency, req.customer_tier)
    store.log_triage(req.title, req.description, result["category"], result["severity"], result["sla_risk"], result["recommended_action"], result["latency_ms"], result["evidence"])
    return result

@app.post("/feedback", response_model=FeedbackResponse)
def feedback(req: FeedbackRequest):
    feedback_id = store.log_feedback(req.event_type, req.event_id, req.rating, req.comment, req.user_id)
    return {"status": "recorded", "feedback_id": feedback_id}

@app.get("/metrics")
def metrics():
    return store.metrics()

@app.get("/logs/{table}")
def logs(table: str, limit: int = 100):
    return store.fetch_table(table, limit=limit)
