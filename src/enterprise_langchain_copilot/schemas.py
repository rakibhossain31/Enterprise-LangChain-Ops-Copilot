from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

class Citation(BaseModel):
    source: str
    chunk_id: str
    score: float = 0.0
    preview: str

class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)
    top_k: int = Field(5, ge=1, le=10)
    user_id: str = "anonymous"
    session_id: str = "default"

class AskResponse(BaseModel):
    question: str
    answer: str
    citations: List[Citation]
    confidence: float
    latency_ms: float
    langchain_used: bool

class TriageRequest(BaseModel):
    title: str
    description: str
    impact: str = Field("medium", description="low, medium, high, critical")
    urgency: str = Field("medium", description="low, medium, high, critical")
    customer_tier: str = Field("standard", description="free, standard, premium, enterprise")

class TriageResponse(BaseModel):
    category: str
    severity: str
    sla_risk: str
    recommended_action: str
    rationale: str
    evidence: List[Citation]
    latency_ms: float

class FeedbackRequest(BaseModel):
    event_type: str = Field(..., description="ask or triage")
    event_id: Optional[int] = None
    rating: int = Field(..., ge=1, le=5)
    comment: str = ""
    user_id: str = "anonymous"

class FeedbackResponse(BaseModel):
    status: str
    feedback_id: int

class EvaluationResult(BaseModel):
    total_questions: int
    retrieval_hit_rate: float
    average_confidence: float
    average_keyword_overlap: float
    details: List[Dict[str, Any]]
