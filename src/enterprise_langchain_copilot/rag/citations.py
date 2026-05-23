from __future__ import annotations
from typing import Any, Dict, List
from enterprise_langchain_copilot.langchain_compat import Document


def citation_preview(text: str, length: int = 220) -> str:
    cleaned = " ".join(text.split())
    if len(cleaned) <= length:
        return cleaned
    return cleaned[: length - 3] + "..."


def build_citations(docs: List[Document]) -> List[Dict[str, Any]]:
    citations = []
    for doc in docs:
        citations.append(
            {
                "source": str(doc.metadata.get("file_name") or doc.metadata.get("source", "unknown")),
                "chunk_id": str(doc.metadata.get("chunk_id", "unknown")),
                "score": float(doc.metadata.get("score", 0.0)),
                "preview": citation_preview(doc.page_content),
            }
        )
    return citations


def format_docs_for_prompt(docs: List[Document]) -> str:
    blocks = []
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("file_name") or doc.metadata.get("source", "unknown")
        chunk_id = doc.metadata.get("chunk_id", "unknown")
        blocks.append(f"[Source {i}: {source} | {chunk_id}]\n{doc.page_content}")
    return "\n\n".join(blocks)
