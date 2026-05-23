from __future__ import annotations
import math
import re
from collections import Counter
from typing import Dict, Iterable, List

STOPWORDS = {"the", "and", "or", "of", "to", "a", "in", "for", "on", "with", "is", "are", "be", "we", "what", "how", "should", "does"}


def term_distribution(queries: Iterable[str], top_n: int = 30) -> Dict[str, float]:
    counts = Counter()
    for query in queries:
        words = re.findall(r"[a-zA-Z][a-zA-Z0-9_-]+", query.lower())
        counts.update([w for w in words if w not in STOPWORDS and len(w) > 2])
    most = counts.most_common(top_n)
    total = sum(c for _, c in most) or 1
    return {term: count / total for term, count in most}


def population_stability_index(reference: Dict[str, float], current: Dict[str, float], epsilon: float = 1e-5) -> float:
    keys = set(reference) | set(current)
    psi = 0.0
    for key in keys:
        ref = max(reference.get(key, 0.0), epsilon)
        cur = max(current.get(key, 0.0), epsilon)
        psi += (cur - ref) * math.log(cur / ref)
    return round(float(psi), 4)


def drift_status(psi: float) -> str:
    if psi >= 0.25:
        return "high"
    if psi >= 0.1:
        return "moderate"
    return "low"
