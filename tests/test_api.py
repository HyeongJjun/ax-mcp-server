from fastapi.testclient import TestClient

from app.api.main import app

client = TestClient(app)


def test_health():
    assert client.get("/api/health").json() == {"status": "ok"}


def test_stats_shape():
    body = client.get("/api/stats").json()
    assert set(body) == {"calls_by_day", "latency", "fail_rate", "low_score_queries"}
