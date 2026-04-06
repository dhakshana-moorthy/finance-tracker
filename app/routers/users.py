from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas, dependencies

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(dependencies.get_db)):
    return crud.create_user(db, user)


@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(dependencies.get_db)):
    return crud.get_user(db, user_id)