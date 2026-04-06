from sqlalchemy.orm import Session
from . import models, schemas


# USERS
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


# TRANSACTIONS
def create_transaction(db: Session, tx: schemas.TransactionCreate, user_id: int):
    db_tx = models.Transaction(**tx.dict(), user_id=user_id)
    db.add(db_tx)
    db.commit()
    db.refresh(db_tx)
    return db_tx


def get_transactions(db: Session, filters: dict = {}):
    query = db.query(models.Transaction)

    if "type" in filters:
        query = query.filter(models.Transaction.type == filters["type"])
    if "category" in filters:
        query = query.filter(models.Transaction.category == filters["category"])

    return query.all()


def delete_transaction(db: Session, tx_id: int):
    tx = db.query(models.Transaction).get(tx_id)
    if tx:
        db.delete(tx)
        db.commit()
    return tx