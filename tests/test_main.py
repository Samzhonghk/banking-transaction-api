from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code ==200
    assert response.json() == {"status":"ok"}


def test_transactions():
    res = client.get("/transactions")

    assert res.status_code == 200
    data = res.json()
    assert len(data) == 1
    assert data[0]["transaction_id"] == 1001
    assert data[0]["amount"] == 85.4
    assert data[0]["status"] == "approved"