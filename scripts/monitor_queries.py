from __future__ import annotations
from pathlib import Path
import json
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from enterprise_langchain_copilot.config import get_settings
from enterprise_langchain_copilot.storage import EventStore
from enterprise_langchain_copilot.monitoring.drift import term_distribution, population_stability_index, drift_status
from enterprise_langchain_copilot.monitoring.reports import save_html_report, save_json_report

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REFERENCE = [
    "checkout latency deploy rollback incident",
    "token exposed revoke rotate logs",
    "data quality missing partitions schema dashboard",
    "cloud cost spend budget idle compute",
]

def main():
    settings = get_settings()
    store = EventStore(settings.database_path)
    rows = store.fetch_table("query_reference", limit=500)
    current = [r["query"] for r in rows] or DEFAULT_REFERENCE
    ref_dist = term_distribution(DEFAULT_REFERENCE)
    cur_dist = term_distribution(current)
    psi = population_stability_index(ref_dist, cur_dist)
    report = {
        "reference_count": len(DEFAULT_REFERENCE),
        "current_count": len(current),
        "reference_distribution": ref_dist,
        "current_distribution": cur_dist,
        "psi": psi,
        "drift_status": drift_status(psi),
    }
    out_json = save_json_report(report, ROOT / "artifacts" / "query_drift_report.json")
    out_html = save_html_report(report, ROOT / "artifacts" / "query_drift_report.html")
    print(json.dumps(report, indent=2))
    print(f"Saved {out_json} and {out_html}")

if __name__ == "__main__":
    main()
