from __future__ import annotations
import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone

class EventStore:
    def __init__(self, db_path: Path | str):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init(self):
        with self._connect() as con:
            con.executescript(
                """
                CREATE TABLE IF NOT EXISTS ask_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT,
                    user_id TEXT,
                    session_id TEXT,
                    question TEXT,
                    answer TEXT,
                    confidence REAL,
                    latency_ms REAL,
                    citations_json TEXT
                );
                CREATE TABLE IF NOT EXISTS triage_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT,
                    title TEXT,
                    description TEXT,
                    category TEXT,
                    severity TEXT,
                    sla_risk TEXT,
                    recommended_action TEXT,
                    latency_ms REAL,
                    evidence_json TEXT
                );
                CREATE TABLE IF NOT EXISTS feedback_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT,
                    event_type TEXT,
                    event_id INTEGER,
                    rating INTEGER,
                    comment TEXT,
                    user_id TEXT
                );
                CREATE TABLE IF NOT EXISTS evaluation_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT,
                    total_questions INTEGER,
                    retrieval_hit_rate REAL,
                    average_confidence REAL,
                    average_keyword_overlap REAL,
                    details_json TEXT
                );
                CREATE TABLE IF NOT EXISTS query_reference (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT,
                    query TEXT
                );
                """
            )

    @staticmethod
    def now() -> str:
        return datetime.now(timezone.utc).isoformat()

    def log_ask(self, user_id: str, session_id: str, question: str, answer: str, confidence: float, latency_ms: float, citations: List[Dict[str, Any]]) -> int:
        with self._connect() as con:
            cur = con.execute(
                "INSERT INTO ask_events (ts,user_id,session_id,question,answer,confidence,latency_ms,citations_json) VALUES (?,?,?,?,?,?,?,?)",
                (self.now(), user_id, session_id, question, answer, confidence, latency_ms, json.dumps(citations)),
            )
            con.execute("INSERT INTO query_reference (ts,query) VALUES (?,?)", (self.now(), question))
            return int(cur.lastrowid)

    def log_triage(self, title: str, description: str, category: str, severity: str, sla_risk: str, recommended_action: str, latency_ms: float, evidence: List[Dict[str, Any]]) -> int:
        with self._connect() as con:
            cur = con.execute(
                "INSERT INTO triage_events (ts,title,description,category,severity,sla_risk,recommended_action,latency_ms,evidence_json) VALUES (?,?,?,?,?,?,?,?,?)",
                (self.now(), title, description, category, severity, sla_risk, recommended_action, latency_ms, json.dumps(evidence)),
            )
            return int(cur.lastrowid)

    def log_feedback(self, event_type: str, event_id: Optional[int], rating: int, comment: str, user_id: str) -> int:
        with self._connect() as con:
            cur = con.execute(
                "INSERT INTO feedback_events (ts,event_type,event_id,rating,comment,user_id) VALUES (?,?,?,?,?,?)",
                (self.now(), event_type, event_id, rating, comment, user_id),
            )
            return int(cur.lastrowid)

    def log_evaluation(self, total_questions: int, retrieval_hit_rate: float, average_confidence: float, average_keyword_overlap: float, details: List[Dict[str, Any]]) -> int:
        with self._connect() as con:
            cur = con.execute(
                "INSERT INTO evaluation_runs (ts,total_questions,retrieval_hit_rate,average_confidence,average_keyword_overlap,details_json) VALUES (?,?,?,?,?,?)",
                (self.now(), total_questions, retrieval_hit_rate, average_confidence, average_keyword_overlap, json.dumps(details)),
            )
            return int(cur.lastrowid)

    def fetch_table(self, table: str, limit: int = 200) -> List[Dict[str, Any]]:
        allowed = {"ask_events", "triage_events", "feedback_events", "evaluation_runs", "query_reference"}
        if table not in allowed:
            raise ValueError(f"Unsupported table: {table}")
        with self._connect() as con:
            con.row_factory = sqlite3.Row
            rows = con.execute(f"SELECT * FROM {table} ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
            return [dict(r) for r in rows]

    def metrics(self) -> Dict[str, Any]:
        with self._connect() as con:
            def one(sql):
                return con.execute(sql).fetchone()[0]
            return {
                "ask_events": one("SELECT COUNT(*) FROM ask_events"),
                "triage_events": one("SELECT COUNT(*) FROM triage_events"),
                "feedback_events": one("SELECT COUNT(*) FROM feedback_events"),
                "evaluation_runs": one("SELECT COUNT(*) FROM evaluation_runs"),
                "avg_latency_ms": one("SELECT COALESCE(AVG(latency_ms),0) FROM ask_events"),
                "avg_confidence": one("SELECT COALESCE(AVG(confidence),0) FROM ask_events"),
            }
