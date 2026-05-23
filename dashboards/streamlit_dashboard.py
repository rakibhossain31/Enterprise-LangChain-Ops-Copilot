from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import streamlit as st

try:
    from enterprise_langchain_copilot.config import get_settings
    from enterprise_langchain_copilot.storage import EventStore
except Exception:
    import sys
    sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
    from enterprise_langchain_copilot.config import get_settings
    from enterprise_langchain_copilot.storage import EventStore

settings = get_settings()
store = EventStore(settings.database_path)

st.set_page_config(page_title="Enterprise LangChain Ops Copilot", layout="wide")
st.title("Enterprise LangChain Ops Copilot Dashboard")
st.caption("Monitoring dashboard for RAG queries, ticket triage, evaluation, and feedback.")

metrics = store.metrics()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Questions", metrics["ask_events"])
col2.metric("Triage Events", metrics["triage_events"])
col3.metric("Feedback", metrics["feedback_events"])
col4.metric("Avg Confidence", f"{metrics['avg_confidence']:.2f}")

st.divider()

section = st.sidebar.radio("View", ["Query Logs", "Triage Logs", "Feedback", "Evaluations", "Artifacts"])

if section == "Query Logs":
    rows = store.fetch_table("ask_events", limit=200)
    df = pd.DataFrame(rows)
    st.subheader("Recent RAG Questions")
    st.dataframe(df, use_container_width=True)
    if not df.empty and "confidence" in df:
        st.line_chart(df.sort_values("id")[["confidence", "latency_ms"]])

elif section == "Triage Logs":
    rows = store.fetch_table("triage_events", limit=200)
    df = pd.DataFrame(rows)
    st.subheader("Recent Ticket Triage Events")
    st.dataframe(df, use_container_width=True)
    if not df.empty and "severity" in df:
        st.bar_chart(df["severity"].value_counts())

elif section == "Feedback":
    rows = store.fetch_table("feedback_events", limit=200)
    df = pd.DataFrame(rows)
    st.subheader("Feedback")
    st.dataframe(df, use_container_width=True)
    if not df.empty and "rating" in df:
        st.bar_chart(df["rating"].value_counts().sort_index())

elif section == "Evaluations":
    rows = store.fetch_table("evaluation_runs", limit=50)
    df = pd.DataFrame(rows)
    st.subheader("Evaluation Runs")
    st.dataframe(df, use_container_width=True)

else:
    st.subheader("Generated Artifacts")
    artifacts = Path("artifacts")
    for path in sorted(artifacts.rglob("*")) if artifacts.exists() else []:
        if path.is_file():
            st.write(str(path))
