from __future__ import annotations
from typing import Dict
from enterprise_langchain_copilot.langchain_compat import tool

CATEGORY_KEYWORDS = {
    "security": ["token", "auth", "permission", "phishing", "breach", "secret", "sso", "mfa"],
    "reliability": ["latency", "timeout", "error", "down", "outage", "deploy", "rollback", "queue"],
    "payments": ["payment", "checkout", "invoice", "charge", "billing", "authorization"],
    "data": ["pipeline", "warehouse", "etl", "schema", "quality", "report", "dashboard"],
    "compliance": ["audit", "retention", "policy", "gdpr", "soc2", "access review"],
    "cost": ["cost", "budget", "spend", "compute", "storage", "cloud bill"],
}

@tool
def classify_ticket_category(title: str, description: str) -> str:
    """Classify an enterprise ticket into a useful operations category."""
    text = f"{title} {description}".lower()
    scores: Dict[str, int] = {}
    for category, terms in CATEGORY_KEYWORDS.items():
        scores[category] = sum(1 for term in terms if term in text)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general"

@tool
def calculate_sla_risk(impact: str, urgency: str, customer_tier: str) -> str:
    """Estimate SLA risk from impact, urgency, and customer tier."""
    values = {"low": 1, "medium": 2, "high": 3, "critical": 4}
    tier_bonus = {"free": 0, "standard": 0, "premium": 1, "enterprise": 2}
    score = values.get(impact.lower(), 2) + values.get(urgency.lower(), 2) + tier_bonus.get(customer_tier.lower(), 0)
    if score >= 9:
        return "critical"
    if score >= 7:
        return "high"
    if score >= 5:
        return "medium"
    return "low"

@tool
def recommend_owner(category: str) -> str:
    """Recommend an owner team based on category."""
    mapping = {
        "security": "Security Operations",
        "reliability": "Site Reliability Engineering",
        "payments": "Payments Platform",
        "data": "Data Platform",
        "compliance": "Governance Risk and Compliance",
        "cost": "Cloud FinOps",
        "general": "Platform Support",
    }
    return mapping.get(category, "Platform Support")
