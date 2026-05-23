from __future__ import annotations
import argparse
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from enterprise_langchain_copilot.rag.ingest import ingest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/sample_docs")
    parser.add_argument("--output", default="artifacts/index")
    args = parser.parse_args()
    docs = ingest(args.input, args.output)
    print(f"Indexed {len(docs)} chunks into {args.output}")

if __name__ == "__main__":
    main()
