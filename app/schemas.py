from pydantic import BaseModel
from datetime import date

class TransactionCreate(BaseModel):
    amount: float
    type: str
    category: str
    date: date
    notes: str | None = None


class TransactionOut(TransactionCreate):
    id: int

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    name: str
    role: str


class UserOut(UserCreate):
    id: int

    class Config:
        from_attributes = True