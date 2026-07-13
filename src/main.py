from fastapi import FastAPI
from src.repository import get_ts
app = FastAPI(title="Banking Transaction API")


@app.get("/health")
def health_check()->dict[str, str]:
    return {"status": "ok"}

@app.get("/transactions")
def get_transactions_list()->list[dict[str, str|int|float]]:
    return get_ts()