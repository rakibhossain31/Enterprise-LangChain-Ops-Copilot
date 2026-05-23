# Architecture Guide

## 1. High-level workflow

The system has five layers.

```text
User question or ticket
        ↓
FastAPI or CLI
        ↓
LangChain orchestration layer
        ↓
Retriever + tools + local generation
        ↓
SQLite logs + dashboard + reports
```

## 2. RAG pipeline

RAG means retrieval augmented generation. Instead of asking a model to answer from memory, the app retrieves relevant internal documents first.

```text
Documents -> chunks -> TF-IDF index -> retrieve top chunks -> prompt -> answer + citations
```

Important files:

- `rag/ingest.py`: loads files and creates chunks.
- `rag/retriever.py`: retrieves relevant chunks.
- `rag/chain.py`: builds a LangChain-style answer chain.
- `rag/citations.py`: formats citation metadata.

## 3. Agentic decision workflow

The project includes a practical workflow for operational ticket triage.

```text
Ticket -> category classifier -> SLA risk tool -> knowledge search tool -> recommendation
```

Important files:

- `agents/tools.py`: tool functions.
- `agents/workflow.py`: combines tools into a decision flow.

## 4. Evaluation

Evaluation checks whether answers are supported by retrieved evidence.

Metrics include:

- Retrieval hit rate
- Citation coverage
- Keyword overlap
- Confidence score
- Latency

Important files:

- `evaluation/metrics.py`
- `evaluation/evaluator.py`

## 5. Monitoring

Monitoring checks whether the system usage changes over time.

Important files:

- `monitoring/drift.py`: query drift using keyword distributions.
- `monitoring/reports.py`: HTML and JSON reports.
- `storage.py`: query, triage, feedback, and evaluation logs.
- `dashboards/streamlit_dashboard.py`: visual dashboard.

## 6. Production extension ideas

To make this production-ready, add:

- Real vector database such as Qdrant, Weaviate, Pinecone, or pgvector.
- Authentication and authorization.
- Secret management.
- LangSmith tracing.
- Real LLM provider integration.
- Human approval workflow.
- Data retention policy.
- Role-based document access.
