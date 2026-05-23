from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict


def save_json_report(report: Dict[str, Any], path: Path | str) -> Path:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return out


def save_html_report(report: Dict[str, Any], path: Path | str) -> Path:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    html = f"""
    <html><head><title>LangChain Copilot Monitoring Report</title></head>
    <body style='font-family: Arial; margin: 40px;'>
      <h1>LangChain Copilot Monitoring Report</h1>
      <h2>Summary</h2>
      <p><b>PSI:</b> {report.get('psi')}</p>
      <p><b>Drift status:</b> {report.get('drift_status')}</p>
      <p><b>Reference queries:</b> {report.get('reference_count')}</p>
      <p><b>Current queries:</b> {report.get('current_count')}</p>
      <h2>Reference terms</h2>
      <pre>{json.dumps(report.get('reference_distribution', {}), indent=2)}</pre>
      <h2>Current terms</h2>
      <pre>{json.dumps(report.get('current_distribution', {}), indent=2)}</pre>
    </body></html>
    """
    out.write_text(html, encoding="utf-8")
    return out
