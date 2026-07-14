# Banking Transaction API

A FastAPI backend that exposes banking transaction data and analytics from a SQLite database.

## Features

- Health check endpoint
- List transactions
- Filter transactions by status
- Pagination with limit and offset
- Get transaction by ID
- Transaction summary endpoint
- Summary by status endpoint
- Transaction risk endpoint
- Request validation and error handling
- Tested with pytest
- Checked with ruff

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | /health | Check API status |
| GET | /transactions | List transactions |
| GET | /transactions?status=approved | Filter by status |
| GET | /transactions?limit=1&offset=1 | Pagination |
| GET | /transactions/{transaction_id} | Get one transaction |
| GET | /transactions/{transaction_id}/risk | Get transaction risk |
| GET | /summary | Overall transaction summary |
| GET | /summary/by-status | Summary grouped by status |

## Run Locally

```bash
python -m uvicorn src.main:app --reload


## Run Test
python -m pytest
python -m ruff check .

## Open
http://127.0.0.1:8000/docs



## Run With Docker

Build the Docker image:

```bash
docker build -t banking-transaction-api .

## Run With Docker

Build the Docker image:



```bash
docker build -t banking-transaction-api .


## Run the API container:
docker run -p 8000:8000 banking-transaction-api


## Open the API:
http://127.0.0.1:8000/health
http://127.0.0.1:8000/docs



