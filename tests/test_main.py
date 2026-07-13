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
    assert len(data) > 1
    assert "transaction_id" in data[0]
    assert "amount" in data[0]
    assert "status" in data[0]


def test_get_transaction_by_id():
    res = client.get("/transactions/1001")
    assert res.status_code == 200
    data =res.json()
    assert data["transaction_id"] == 1001
    assert data["amount"] == 85.4

def test_get_transaction_by_id_not_found():
    res = client.get("/transactions/99999")
    assert res.status_code == 404
    assert res.json() == {"detail": "Transaction not found"}


def test_summary():
    res = client.get("/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["total_transactions"] == 3
    assert data["total_amount"] == 386.39
    assert "average_amount" in data

