from fastapi import FastAPI
from .database import Base, engine
from .routers import transactions, users, analytics

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracker API")

app.include_router(users.router)
app.include_router(transactions.router)
app.include_router(analytics.router)


@app.get("/")
def home():
    return {
        "message": "Finance Tracker API is running",
        "docs": "/docs"
    }