from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Specialty
from schemas import SpecialtyOut

router = APIRouter(prefix="/specialties", tags=["Especialidades"])


@router.get("/", response_model=List[SpecialtyOut])
def list_specialties(db: Session = Depends(get_db)):
    """Lista todas as especialidades disponíveis."""
    return db.query(Specialty).all()
