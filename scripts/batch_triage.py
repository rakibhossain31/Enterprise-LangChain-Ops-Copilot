from __future__ import annotations
import argparse
from pathlib import Path
import sys
import pandas as pd
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from enterprise_langchain_copilot.config import get_settings
from enterprise_langchain_copilot.rag.ingest import ingest, load_saved_documents
from enterprise_langchain_copilot.rag.chain import RAGService
from enterprise_langchain_copilot.agents.workflow import TriageWorkflow

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/tickets/sample_tickets.csv")
    parser.add_argument("--output", default="artifacts/batch_triage.csv")
    args = parser.parse_args()
    settings = get_settings()
    docs = load_saved_documents(settings.index_dir)
    if not docs:
        docs = ingest(ROOT / "data" / "sample_docs", settings.index_dir)
    workflow = TriageWorkflow(RAGService(docs))
    df = pd.read_csv(args.input)
    outputs = []
    for _, row in df.iterrows():
        result = workflow.run(str(row["title"]), str(row["description"]), str(row.get("impact", "medium")), str(row.get("urgency", "medium")), str(row.get("customer_tier", "standard")))
        outputs.append({**row.to_dict(), **{k: v for k, v in result.items() if k != "evidence"}})
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(outputs).to_csv(out, index=False)
    print(f"Saved {out}")

if __name__ == "__main__":
    main()
