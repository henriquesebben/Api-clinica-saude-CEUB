from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from database import get_db
from models import Professional
from schemas import ProfessionalOut

router = APIRouter(prefix="/professionals", tags=["Profissionais"])


@router.get("/", response_model=List[ProfessionalOut])
def list_professionals(
    specialty_id: Optional[int] = Query(None, description="Filtrar por especialidade"),
    name: Optional[str] = Query(None, description="Buscar por nome"),
    db: Session = Depends(get_db),
):
    """Lista profissionais com filtro opcional por especialidade ou nome."""
    query = db.query(Professional).options(joinedload(Professional.specialty))
    if specialty_id:
        query = query.filter(Professional.specialty_id == specialty_id)
    if name:
        query = query.filter(Professional.name.ilike(f"%{name}%"))
    return query.all()


@router.get("/{professional_id}", response_model=ProfessionalOut)
def get_professional(professional_id: int, db: Session = Depends(get_db)):
    prof = db.query(Professional).options(joinedload(Professional.specialty)).filter(
        Professional.id == professional_id
    ).first()
    if not prof:
        raise HTTPException(status_code=404, detail="Profissional não encontrado")
    return prof
