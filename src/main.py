from fastapi import FastAPI, HTTPException, Query
from src.config import load_config
from src.schemas import StatusSummary, Summary, Transaction
from src.repository import get_ts, get_transaction_by_id, get_transaction_summary, get_transaction_summary_by_status, get_transaction_risk

app = FastAPI(title="Banking Transaction API")
config = load_config()
allowed_statuses = set(config["allowed_statuses"])


@app.get("/health")
def health_check()->dict[str, str]:
    return {"status": "ok"}

@app.get("/transactions", response_model=list[Transaction])
def get_transactions_list(
    status: str|None=None, 
    limit: int=Query(default=10, ge=1, le=100),
    offset: int=Query(default=0, ge=0),
    )->list[dict[str, str|int|float]]:
    if status is not None and status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status" )
    
    return get_ts(status, limit, offset)


@app.get("/transactions/{transaction_id}", response_model=Transaction)
def read_transaction(transaction_id: int)->dict[str, str|int|float]:
    t =  get_transaction_by_id(transaction_id)

    if t is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return t

@app.get("/summary", response_model=Summary)
def read_summary()-> dict[str, int|float]:
    return get_transaction_summary()

@app.get("/summary/by-status", response_model=list[StatusSummary])
def read_summary_by_status()->list[dict[str, int|float|str]]:
    return get_transaction_summary_by_status()

@app.get("/transactions/{transaction_id}/risk")
def read_transaction_risk(transaction_id:int):
    risk_reasons = get_transaction_risk(transaction_id)
    if risk_reasons is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found",

        )
    
    return risk_reasons