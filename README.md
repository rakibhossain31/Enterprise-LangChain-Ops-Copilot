# Enterprise LangChain Ops Copilot

A production-style **LangChain** project for enterprise knowledge search, incident triage, decision support, evaluation, and monitoring.

This project is designed as a recruiter-facing portfolio project. It shows how to build an LLM application beyond a simple chatbot: document ingestion, retrieval augmented generation, tool workflows, API serving, dashboarding, evaluation, feedback, monitoring, Docker, and CI.

## What the system does

The app acts like an internal AI copilot for an engineering, security, or operations team.

It can:

- Ingest internal documents such as runbooks, policies, service guides, and incident notes.
- Answer questions using retrieved evidence and citations.
- Triage operational tickets using LangChain-style tools.
- Estimate severity, SLA risk, category, recommended next action, and supporting knowledge sources.
- Store query logs, triage results, feedback, and evaluation metrics in SQLite.
- Run offline evaluation for retrieval quality and answer grounding.
- Monitor query drift and usage trends.
- Serve everything through FastAPI and a Streamlit dashboard.

## Why this project is impressive

Most LLM projects stop at calling an API. This project demonstrates the full engineering system around an LLM application:

```text
Document ingestion -> chunking -> retrieval -> prompt orchestration -> grounded answer
-> tool workflow -> API -> dashboard -> logs -> feedback -> evaluation -> monitoring
```

It is intentionally built to run without a paid LLM key by using a deterministic local response engine for demo and testing. If you provide an OpenAI key, you can extend the provider in `src/enterprise_langchain_copilot/llm/provider.py`.

## Tech stack

- Python
- LangChain / LangChain Core concepts
- FastAPI
- Streamlit
- SQLite
- Scikit-learn TF-IDF retrieval
- Pandas / NumPy
- Docker
- GitHub Actions
- Pytest

## Project structure

```text
enterprise-langchain-ops-copilot/
├── src/enterprise_langchain_copilot/
│   ├── api/                 FastAPI backend
│   ├── agents/              LangChain-style tools and triage workflow
│   ├── evaluation/          RAG and decision evaluation logic
│   ├── llm/                 Local LLM provider and optional provider hooks
│   ├── monitoring/          Query drift and monitoring report utilities
│   ├── rag/                 Ingestion, retrieval, RAG chain, citations
│   ├── config.py            Runtime settings
│   ├── schemas.py           Request and response models
│   └── storage.py           SQLite logging layer
├── dashboards/              Streamlit monitoring dashboard
├── scripts/                 CLI scripts for demo, ingestion, evaluation, monitoring
├── data/                    Sample docs, tickets, and evaluation questions
├── tests/                   Automated tests
├── artifacts/               Generated index, database, reports
├── .github/workflows/       GitHub Actions CI
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/run_demo.py
```

## Run the API

```bash
PYTHONPATH=src uvicorn enterprise_langchain_copilot.api.main:app --host 0.0.0.0 --port 8000 --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Run the dashboard

```bash
PYTHONPATH=src streamlit run dashboards/streamlit_dashboard.py
```

Open:

```text
http://localhost:8501
```

## Useful commands

Generate sample data:

```bash
python scripts/generate_sample_data.py
```

Ingest documents:

```bash
python scripts/ingest_documents.py --input data/sample_docs --output artifacts/index
```

Ask a question through the local CLI demo:

```bash
python scripts/run_demo.py
```

Evaluate the RAG system:

```bash
python scripts/evaluate_rag.py
```

Run query drift monitoring:

```bash
python scripts/monitor_queries.py
```

Batch triage tickets:

```bash
python scripts/batch_triage.py --input data/tickets/sample_tickets.csv --output artifacts/batch_triage.csv
```

Run tests:

```bash
pytest -q
```

## API examples

Ask a question:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What should we do if checkout latency increases?"}'
```

Triage a ticket:

```bash
curl -X POST http://127.0.0.1:8000/triage \
  -H "Content-Type: application/json" \
  -d '{"title":"Payment failures for premium customers","description":"Checkout payment authorization errors increased after deploy.","impact":"high","urgency":"high","customer_tier":"enterprise"}'
```

## Docker

```bash
docker compose up --build
```

API:

```text
http://localhost:8000/docs
```

Dashboard:

```text
http://localhost:8501
```

## Resume description

**Enterprise LangChain Ops Copilot**  
*Python, LangChain, FastAPI, Streamlit, SQLite, Scikit-learn, Docker, GitHub Actions*

Built a production-style enterprise AI copilot using LangChain for citation-backed RAG, operational ticket triage, tool-based decision workflows, evaluation, monitoring, and feedback logging. Developed FastAPI endpoints, a Streamlit observability dashboard, SQLite audit storage, Docker deployment, and GitHub Actions CI.

## Safety and limitations

This is a portfolio and educational project. It uses synthetic/sample documents and deterministic local generation by default. It should not be used for real operational decisions without human review, stronger security controls, access control, production monitoring, and domain-specific validation.
