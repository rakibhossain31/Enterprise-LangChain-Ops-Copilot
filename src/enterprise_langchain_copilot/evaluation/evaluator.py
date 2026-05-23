from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict, List
from enterprise_langchain_copilot.evaluation.metrics import citation_hit, keyword_overlap
from enterprise_langchain_copilot.rag.chain import RAGService


def load_eval_questions(path: Path | str) -> List[Dict[str, Any]]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def evaluate_questions(rag_service: RAGService, questions: List[Dict[str, Any]]) -> Dict[str, Any]:
    details = []
    hits = []
    overlaps = []
    confidences = []
    for item in questions:
        result = rag_service.answer(item["question"], top_k=5)
        hit = citation_hit(item.get("expected_source", ""), result["citations"])
        overlap = keyword_overlap(item.get("expected_terms", []), result["answer"])
        hits.append(1.0 if hit else 0.0)
        overlaps.append(overlap)
        confidences.append(result["confidence"])
        details.append(
            {
                "question": item["question"],
                "expected_source": item.get("expected_source", ""),
                "retrieval_hit": hit,
                "keyword_overlap": overlap,
                "confidence": result["confidence"],
                "top_citation": result["citations"][0] if result["citations"] else None,
            }
        )
    total = len(questions)
    return {
        "total_questions": total,
        "retrieval_hit_rate": round(sum(hits) / total, 3) if total else 0.0,
        "average_confidence": round(sum(confidences) / total, 3) if total else 0.0,
        "average_keyword_overlap": round(sum(overlaps) / total, 3) if total else 0.0,
        "details": details,
    }
