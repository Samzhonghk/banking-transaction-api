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

def test_summary_by_status():
    res = client.get("/summary/by-status")
    assert res.status_code == 200
    data = res.json()
    assert "status" in data[0]
    assert "transaction_count" in data[0]
    assert "total_amount" in data[0]



def test_transactions_invalid_status():
    res = client.get("/transactions?status=random")
    assert res.status_code == 400
    assert res.json() == {
        "detail": "Invalid status"
    }

def test_transaction_limit():
    res = client.get("/transactions?limit=1")
    assert res.status_code == 200
    assert len(res.json()) == 1


def test_transactions_offset():
    first = client.get("/transactions?limit=1&offset=0").json()[0]
    second = client.get("/transactions?limit=1&offset=1").json()[0]
    assert first["transaction_id"] != second["transaction_id"]

def test_transactions_invalid_limit():
    res = client.get("/transactions?limit=0")
    assert res.status_code == 422

def test_transaction_risk():
    res = client.get("/transactions/1001/risk")
    assert res.status_code == 200
    data = res.json()
    assert "risk_reasons" in data

def test_transaction_risk_not_found():
    res = client.get("/transactions/9999/risk")
    assert res.status_code == 404