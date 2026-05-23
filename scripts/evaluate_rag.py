from __future__ import annotations
from pathlib import Path
import json
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from enterprise_langchain_copilot.config import get_settings
from enterprise_langchain_copilot.storage import EventStore
from enterprise_langchain_copilot.rag.ingest import ingest, load_saved_documents
from enterprise_langchain_copilot.rag.chain import RAGService
from enterprise_langchain_copilot.evaluation.evaluator import load_eval_questions, evaluate_questions

ROOT = Path(__file__).resolve().parents[1]

def main():
    settings = get_settings()
    docs = load_saved_documents(settings.index_dir)
    if not docs:
        docs = ingest(ROOT / "data" / "sample_docs", settings.index_dir)
    rag = RAGService(docs, top_k=5)
    questions = load_eval_questions(ROOT / "data" / "evaluation" / "eval_questions.json")
    result = evaluate_questions(rag, questions)
    out = ROOT / "artifacts" / "evaluation_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    EventStore(settings.database_path).log_evaluation(result["total_questions"], result["retrieval_hit_rate"], result["average_confidence"], result["average_keyword_overlap"], result["details"])
    print(json.dumps(result, indent=2))
    print(f"Saved {out}")

if __name__ == "__main__":
    main()
