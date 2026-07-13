from fastapi import FastAPI
app = FastAPI(title="Banking Transaction API")


@app.get("/health")
def health_check()->dict[str, str]:
    return {"status": "ok"}

@app.get("/transactions")
def get_transactions_list()->list[dict[str, str|int|float]]:
    return [
        {
            "transaction_id": 1001,
            "account_id": 101,
            "merchant_id": 201,
            "transaction_time": "2024-02-01 09:15:00",
            "amount": 85.4,
            "currency": "NZD",
            "status": "approved",
            "channel": "card",
        }
    ]