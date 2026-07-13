from fastapi import FastAPI, HTTPException
from src.config import load_config
from src.repository import get_ts, get_transaction_by_id, get_transaction_summary, get_transaction_summary_by_status

app = FastAPI(title="Banking Transaction API")
config = load_config()
allowed_statuses = set(config["allowed_statuses"])


@app.get("/health")
def health_check()->dict[str, str]:
    return {"status": "ok"}

@app.get("/transactions")
def get_transactions_list(status: str|None=None)->list[dict[str, str|int|float]]:
    if status is not None and status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status" )
    
    return get_ts(status)


@app.get("/transactions/{transaction_id}")
def read_transaction(transaction_id: int)->dict[str, str|int|float]:
    t =  get_transaction_by_id(transaction_id)

    if t is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return t

@app.get("/summary")
def read_summary()-> dict[str, int|float]:
    return get_transaction_summary()

@app.get("/summary/by-status")
def read_summary_by_status()->list[dict[str, int|float|str]]:
    return get_transaction_summary_by_status()