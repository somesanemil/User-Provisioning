from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.api.deps import get_db
from app.crud import crud
from app.schemas import schemas

router = APIRouter()

@router.get("/", response_model=List[schemas.Application])
def get_applications(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all active applications"""
    applications = crud.get_applications(db, skip=skip, limit=limit)
    return applications 