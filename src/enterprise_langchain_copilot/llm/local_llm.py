from __future__ import annotations
import re
from typing import List

STOPWORDS = {"the", "and", "or", "of", "to", "a", "in", "for", "on", "with", "is", "are", "be", "we", "what", "how", "should"}


def _keywords(text: str, limit: int = 8) -> List[str]:
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9_-]+", text.lower())
    seen = []
    for w in words:
        if w not in STOPWORDS and w not in seen and len(w) > 2:
            seen.append(w)
    return seen[:limit]


def local_grounded_generation(question: str, context: str) -> str:
    """Deterministic local response used for demo and tests.

    It behaves like a safe, grounded mini-LLM: it extracts useful sentences from
    retrieved context and turns them into a structured answer.
    """
    q_keywords = _keywords(question)
    sentences = re.split(r"(?<=[.!?])\s+", context.replace("\n", " "))
    ranked = []
    for s in sentences:
        score = sum(1 for k in q_keywords if k in s.lower())
        if score > 0:
            ranked.append((score, s.strip()))
    ranked.sort(reverse=True, key=lambda x: x[0])
    evidence = [s for _, s in ranked[:4] if s]
    if not evidence:
        evidence = ["The provided knowledge base does not contain enough direct evidence to answer confidently."]
    answer_lines = [
        "Grounded answer:",
        f"- The most relevant evidence points to: {evidence[0]}",
    ]
    for item in evidence[1:3]:
        answer_lines.append(f"- Supporting detail: {item}")
    answer_lines.extend(
        [
            "Recommended next step:",
            "- Verify the cited source, assign an owner, and document the final decision before taking production action.",
            "Confidence note:",
            "- This answer is based only on retrieved project documents and should be reviewed by a human owner.",
        ]
    )
    return "\n".join(answer_lines)
