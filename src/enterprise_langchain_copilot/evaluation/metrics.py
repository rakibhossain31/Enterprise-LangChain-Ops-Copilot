from __future__ import annotations
import re
from typing import Iterable, List, Set

STOPWORDS = {"the", "and", "or", "of", "to", "a", "in", "for", "on", "with", "is", "are", "be", "we", "what", "how", "should", "does"}


def tokens(text: str) -> Set[str]:
    return {t for t in re.findall(r"[a-zA-Z][a-zA-Z0-9_-]+", text.lower()) if t not in STOPWORDS and len(t) > 2}


def keyword_overlap(expected_terms: Iterable[str], answer: str) -> float:
    expected = {str(t).lower() for t in expected_terms if str(t).strip()}
    if not expected:
        return 0.0
    answer_tokens = tokens(answer)
    return round(len(expected.intersection(answer_tokens)) / len(expected), 3)


def citation_hit(expected_source: str, citations: List[dict]) -> bool:
    expected = expected_source.lower()
    return any(expected in str(c.get("source", "")).lower() for c in citations)
