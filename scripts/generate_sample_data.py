from __future__ import annotations
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

DOCS = {
    "checkout_latency_runbook.md": """
# Checkout Latency Runbook

Symptoms include elevated p95 latency, payment authorization timeouts, queue backlog, and customer complaints during checkout.

Immediate response steps:
1. Check recent deployments in the checkout and payments services.
2. Compare p95 and p99 latency against the last 24 hour baseline.
3. Inspect payment provider error rate and retry volume.
4. If enterprise customers are affected, classify as SEV-2 or higher.
5. Roll back the most recent risky deployment if error rate increases after release.
6. Open an incident channel and assign the Payments Platform owner.

Long-term prevention includes load testing, circuit breakers, canary deployments, and provider failover drills.
""",
    "security_access_policy.md": """
# Security Access Policy

All production access must use SSO and MFA. Shared accounts are prohibited. Secrets must not be stored in tickets, chat messages, notebooks, or source code.

If a token or secret is exposed:
1. Revoke the credential immediately.
2. Preserve logs for investigation.
3. Identify affected systems and permissions.
4. Rotate dependent credentials.
5. Create a security incident if production data or customer access may be affected.

Access reviews must be performed quarterly for privileged roles.
""",
    "data_quality_playbook.md": """
# Data Quality Playbook

Data quality incidents include schema changes, missing partitions, duplicate rows, dashboard mismatches, and failed ETL jobs.

Response steps:
1. Validate upstream freshness and row counts.
2. Compare schema with the contract in the data catalog.
3. Quarantine suspicious data before it reaches executive dashboards.
4. Notify stakeholders if business reporting is affected.
5. Backfill only after root cause is confirmed.

Critical finance or compliance dashboards require same-day resolution.
""",
    "cloud_cost_governance.md": """
# Cloud Cost Governance

Cloud cost anomalies can come from oversized compute jobs, idle notebooks, duplicate data storage, high-cardinality logs, and unexpected traffic.

Recommended actions:
1. Check daily spend by service, team, and environment.
2. Stop idle compute resources.
3. Add budgets and alerts for high-growth services.
4. Review storage lifecycle policies.
5. Escalate to Cloud FinOps if weekly spend is forecast to exceed budget by more than 15 percent.
""",
    "incident_communication.md": """
# Incident Communication Standard

For SEV-1 incidents, open a dedicated incident channel, assign incident commander, assign communications owner, and provide updates every 30 minutes.

For SEV-2 incidents, assign an owner and update stakeholders hourly until impact is mitigated.

Each incident must include customer impact, systems affected, timeline, mitigation, root cause, and follow-up actions.
""",
}

TICKETS = [
    {"title": "Payment authorization timeouts for enterprise customers", "description": "Checkout failures increased after deployment and p95 latency doubled.", "impact": "high", "urgency": "high", "customer_tier": "enterprise"},
    {"title": "Possible token exposed in support ticket", "description": "A user pasted an API token into a ticket while debugging access issues.", "impact": "high", "urgency": "high", "customer_tier": "standard"},
    {"title": "Finance dashboard missing rows", "description": "Daily revenue dashboard has missing partitions after an ETL schema change.", "impact": "medium", "urgency": "high", "customer_tier": "premium"},
    {"title": "Cloud bill forecast exceeds budget", "description": "Compute spend is up 30 percent due to idle notebooks and duplicated jobs.", "impact": "medium", "urgency": "medium", "customer_tier": "standard"},
]

EVAL = [
    {"question": "What should we do if checkout latency increases after a deploy?", "expected_source": "checkout_latency_runbook.md", "expected_terms": ["deployments", "latency", "rollback", "incident"]},
    {"question": "What is the response if a token is exposed?", "expected_source": "security_access_policy.md", "expected_terms": ["revoke", "logs", "rotate", "security"]},
    {"question": "How should we handle missing rows in an executive dashboard?", "expected_source": "data_quality_playbook.md", "expected_terms": ["schema", "quarantine", "stakeholders", "backfill"]},
    {"question": "What should be checked for a cloud cost anomaly?", "expected_source": "cloud_cost_governance.md", "expected_terms": ["spend", "idle", "budgets", "storage"]},
]


def main():
    (DATA / "sample_docs").mkdir(parents=True, exist_ok=True)
    (DATA / "tickets").mkdir(parents=True, exist_ok=True)
    (DATA / "evaluation").mkdir(parents=True, exist_ok=True)
    for name, text in DOCS.items():
        (DATA / "sample_docs" / name).write_text(text.strip() + "\n", encoding="utf-8")
    with (DATA / "tickets" / "sample_tickets.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(TICKETS[0].keys()))
        writer.writeheader()
        writer.writerows(TICKETS)
    (DATA / "evaluation" / "eval_questions.json").write_text(json.dumps(EVAL, indent=2), encoding="utf-8")
    print(f"Generated sample data under {DATA}")

if __name__ == "__main__":
    main()
