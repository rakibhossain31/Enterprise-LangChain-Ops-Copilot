from __future__ import annotations
import time
from typing import Any, Dict, List
from enterprise_langchain_copilot.agents.tools import classify_ticket_category, calculate_sla_risk, recommend_owner
from enterprise_langchain_copilot.rag.chain import RAGService

class TriageWorkflow:
    """Tool-based workflow for ticket triage.

    In production, this could be replaced by a LangChain agent executor or LangGraph
    workflow. For a portfolio project, this deterministic workflow is easier to test
    and safer while still demonstrating tool orchestration.
    """
    def __init__(self, rag_service: RAGService):
        self.rag_service = rag_service

    def run(self, title: str, description: str, impact: str, urgency: str, customer_tier: str) -> Dict[str, Any]:
        start = time.perf_counter()
        category = classify_ticket_category.invoke({"title": title, "description": description}) if hasattr(classify_ticket_category, "invoke") else classify_ticket_category(title, description)
        sla_risk = calculate_sla_risk.invoke({"impact": impact, "urgency": urgency, "customer_tier": customer_tier}) if hasattr(calculate_sla_risk, "invoke") else calculate_sla_risk(impact, urgency, customer_tier)
        owner = recommend_owner.invoke({"category": category}) if hasattr(recommend_owner, "invoke") else recommend_owner(category)
        knowledge_query = f"{category} {title} {description} incident runbook policy recommended action"
        rag = self.rag_service.answer(knowledge_query, top_k=3)
        severity = self._severity_from_risk(sla_risk)
        action = self._action(category, severity, owner)
        rationale = (
            f"The ticket was classified as {category}. SLA risk is {sla_risk} based on impact={impact}, "
            f"urgency={urgency}, and customer_tier={customer_tier}. Recommended owner is {owner}."
        )
        return {
            "category": category,
            "severity": severity,
            "sla_risk": sla_risk,
            "recommended_action": action,
            "rationale": rationale,
            "evidence": rag["citations"],
            "latency_ms": round((time.perf_counter() - start) * 1000, 2),
        }

    @staticmethod
    def _severity_from_risk(risk: str) -> str:
        return {"critical": "SEV-1", "high": "SEV-2", "medium": "SEV-3", "low": "SEV-4"}.get(risk, "SEV-3")

    @staticmethod
    def _action(category: str, severity: str, owner: str) -> str:
        if severity == "SEV-1":
            return f"Page {owner}, open an incident channel, freeze risky deploys, and provide executive update within 30 minutes."
        if severity == "SEV-2":
            return f"Assign {owner}, create incident ticket, review recent changes, and update stakeholders hourly."
        if category == "security":
            return f"Route to {owner}, preserve logs, validate access scope, and start containment checklist."
        return f"Assign to {owner}, confirm reproduction steps, collect logs, and schedule a fix based on priority."
