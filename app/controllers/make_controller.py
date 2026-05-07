from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database_dependencies import get_db
from app.utils import database_crud

router = APIRouter()


# Route defined for read operations on Make.

@router.get("/make")
def get_make(db: Session = Depends(get_db)):
    return database_crud.get_make(db)

