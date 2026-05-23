from fastapi.testclient import TestClient
from enterprise_langchain_copilot.api.main import app


def test_health_endpoint():
    client = TestClient(app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_ask_endpoint():
    client = TestClient(app)
    res = client.post("/ask", json={"question": "What should we do for checkout latency?"})
    assert res.status_code == 200
    body = res.json()
    assert body["answer"]
    assert body["citations"]
