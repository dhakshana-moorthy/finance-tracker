# Finance Tracker API

A simple FastAPI backend for tracking users and financial transactions.

## Project structure

- `app/main.py`: FastAPI app entrypoint
- `app/models.py`: SQLAlchemy models
- `app/schemas.py`: Pydantic schemas
- `app/crud.py`: database operations
- `app/routers/`: API routers (`users`, `transactions`, `analytics`)
- `app/database.py`: DB engine/session setup
- `app/dependencies.py`: shared FastAPI dependencies
- `app/requirements.txt`: Python dependencies

## Prerequisites

- Python 3.10+ (tested on Python 3.14)

## Install dependencies

```bash
python -m pip install -r app/requirements.txt
```

## Run the API

```bash
python -m uvicorn app.main:app --reload
```

Server URL: `http://127.0.0.1:8000`

Interactive docs: `http://127.0.0.1:8000/docs`

## Optional quick check

After starting the server, open:

- `GET /docs`
- `GET /analytics/summary`
