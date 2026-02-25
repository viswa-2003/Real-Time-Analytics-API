from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health():

    res = client.get("/health")

    assert res.status_code == 200


def test_create_metric():

    res = client.post("/api/metrics", json={
        "timestamp": "2024-01-01T00:00:00",
        "value": 10,
        "type": "cpu"
    })

    assert res.status_code == 200