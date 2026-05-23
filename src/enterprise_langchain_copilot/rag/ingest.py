from __future__ import annotations
import json
from pathlib import Path
from typing import Iterable, List
from enterprise_langchain_copilot.langchain_compat import Document

SUPPORTED_SUFFIXES = {".md", ".txt", ".csv"}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def discover_files(input_dir: Path | str) -> List[Path]:
    root = Path(input_dir)
    files = [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED_SUFFIXES]
    return sorted(files)


def simple_chunk_text(text: str, chunk_size: int = 900, overlap: int = 120) -> List[str]:
    text = "\n".join(line.rstrip() for line in text.splitlines() if line.strip())
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end]
        chunks.append(chunk)
        if end == len(text):
            break
        start = max(0, end - overlap)
    return chunks


def load_documents(input_dir: Path | str, chunk_size: int = 900, overlap: int = 120) -> List[Document]:
    docs: List[Document] = []
    for path in discover_files(input_dir):
        text = read_text(path)
        chunks = simple_chunk_text(text, chunk_size=chunk_size, overlap=overlap)
        for i, chunk in enumerate(chunks):
            docs.append(
                Document(
                    page_content=chunk,
                    metadata={
                        "source": str(path),
                        "file_name": path.name,
                        "chunk_id": f"{path.stem}-{i:04d}",
                        "chunk_index": i,
                    },
                )
            )
    return docs


def save_documents(docs: List[Document], output_dir: Path | str) -> Path:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    payload = [{"page_content": d.page_content, "metadata": dict(d.metadata)} for d in docs]
    out_file = output / "documents.json"
    out_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out_file


def load_saved_documents(index_dir: Path | str) -> List[Document]:
    doc_file = Path(index_dir) / "documents.json"
    if not doc_file.exists():
        return []
    payload = json.loads(doc_file.read_text(encoding="utf-8"))
    return [Document(page_content=item["page_content"], metadata=item.get("metadata", {})) for item in payload]


def ingest(input_dir: Path | str, output_dir: Path | str) -> List[Document]:
    docs = load_documents(input_dir)
    save_documents(docs, output_dir)
    return docs
