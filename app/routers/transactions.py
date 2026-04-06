from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from .. import crud, schemas, dependencies

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/")
def create(tx: schemas.TransactionCreate, user_id: int, db: Session = Depends(dependencies.get_db)):
    return crud.create_transaction(db, tx, user_id)


@router.get("/")
def read(type: str = Query(None), category: str = Query(None), db: Session = Depends(dependencies.get_db)):
    filters = {}
    if type:
        filters["type"] = type
    if category:
        filters["category"] = category
    return crud.get_transactions(db, filters)


@router.delete("/{tx_id}")
def delete(tx_id: int, db: Session = Depends(dependencies.get_db)):
    return crud.delete_transaction(db, tx_id)