from __future__ import annotations
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))
sys.path.append(str(ROOT))

from enterprise_langchain_copilot.config import get_settings
from enterprise_langchain_copilot.storage import EventStore
from enterprise_langchain_copilot.rag.ingest import ingest
from enterprise_langchain_copilot.rag.chain import RAGService
from enterprise_langchain_copilot.agents.workflow import TriageWorkflow
from scripts.generate_sample_data import main as generate_sample_data


def main():
    generate_sample_data()
    settings = get_settings()
    store = EventStore(settings.database_path)
    docs = ingest(ROOT / "data" / "sample_docs", settings.index_dir)
    rag = RAGService(docs, top_k=5)

    print("\n=== RAG question ===")
    question = "What should we do if checkout latency increases after a deploy?"
    answer = rag.answer(question)
    print(answer["answer"])
    print("Citations:", answer["citations"][:2])
    store.log_ask("demo", "demo", question, answer["answer"], answer["confidence"], answer["latency_ms"], answer["citations"])

    print("\n=== Ticket triage ===")
    workflow = TriageWorkflow(rag)
    triage = workflow.run(
        title="Payment authorization timeouts for enterprise customers",
        description="Checkout failures increased after deployment and p95 latency doubled.",
        impact="high",
        urgency="high",
        customer_tier="enterprise",
    )
    print(triage)
    store.log_triage("Payment authorization timeouts for enterprise customers", "Checkout failures increased after deployment and p95 latency doubled.", triage["category"], triage["severity"], triage["sla_risk"], triage["recommended_action"], triage["latency_ms"], triage["evidence"])
    print("\nDemo complete. Open the Streamlit dashboard to inspect logs.")

if __name__ == "__main__":
    main()
