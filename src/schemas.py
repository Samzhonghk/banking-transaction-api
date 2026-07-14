from pydantic import BaseModel
class Transaction(BaseModel):
    transaction_id: int
    account_id: int
    merchant_id: int
    transaction_time: str
    amount: float
    currency: str
    status: str
    channel: str


class Summary(BaseModel):
    total_transactions: int
    total_amount: float
    average_amount: float

class StatusSummary(BaseModel):
    status: str
    transaction_count: int
    total_amount: float