from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from datetime import date
import re
from database import get_db
from models import Appointment, Availability, Professional
from schemas import AppointmentCreate, AppointmentOut, AvailabilityOut

router = APIRouter(prefix="/appointments", tags=["Agendamentos"])


# ── Disponibilidade ────────────────────────────────────────
@router.get("/availability/{professional_id}", response_model=List[AvailabilityOut])
def get_availability(professional_id: int, db: Session = Depends(get_db)):
    """Retorna horários disponíveis de um profissional a partir de hoje."""
    slots = (
        db.query(Availability)
        .filter(
            Availability.professional_id == professional_id,
            Availability.is_available == True,
            Availability.date >= date.today(),
        )
        .order_by(Availability.date, Availability.time_slot)
        .all()
    )
    return slots


# ── Criar agendamento ──────────────────────────────────────
@router.post("/", response_model=AppointmentOut, status_code=201)
def create_appointment(payload: AppointmentCreate, db: Session = Depends(get_db)):
    """Cria um novo agendamento e marca o horário como indisponível."""
    slot = db.query(Availability).filter(
        Availability.id == payload.availability_id,
        Availability.is_available == True,
    ).first()
    if not slot:
        raise HTTPException(status_code=400, detail="Horário indisponível ou já reservado")

    appointment = Appointment(
        patient_name=payload.patient_name,
        cpf=payload.cpf,
        professional_id=payload.professional_id,
        availability_id=payload.availability_id,
    )
    slot.is_available = False
    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    # Carrega relacionamentos para resposta
    return (
        db.query(Appointment)
        .options(
            joinedload(Appointment.professional).joinedload(Professional.specialty),
            joinedload(Appointment.availability),
        )
        .filter(Appointment.id == appointment.id)
        .first()
    )


# ── Consultar por CPF e/ou nome ─────────────────────────────
@router.get("/search", response_model=List[AppointmentOut])
def search_appointments(
    cpf: Optional[str] = Query(None, description="CPF do paciente"),
    name: Optional[str] = Query(None, description="Nome do paciente (busca parcial)"),
    db: Session = Depends(get_db),
):
    """Consulta agendamentos por CPF e/ou nome do paciente (busca independente: basta um dos dois casar)."""
    if not cpf and not name:
        raise HTTPException(status_code=400, detail="Informe o CPF ou o nome do paciente")

    query = db.query(Appointment).options(
        joinedload(Appointment.professional).joinedload(Professional.specialty),
        joinedload(Appointment.availability),
    )

    conditions = []
    if cpf:
        digits = re.sub(r"\D", "", cpf)
        formatted = f"{digits[:3]}.{digits[3:6]}.{digits[6:9]}-{digits[9:]}" if len(digits) == 11 else cpf
        conditions.append(Appointment.cpf == formatted)
    if name:
        conditions.append(Appointment.patient_name.ilike(f"%{name}%"))

    query = query.filter(or_(*conditions))

    return query.order_by(Appointment.created_at.desc()).all()


# ── Cancelar agendamento ───────────────────────────────────
@router.patch("/{appointment_id}/cancel", response_model=AppointmentOut)
def cancel_appointment(appointment_id: int, db: Session = Depends(get_db)):
    """Cancela um agendamento e libera o horário."""
    appt = (
        db.query(Appointment)
        .options(
            joinedload(Appointment.professional).joinedload(Professional.specialty),
            joinedload(Appointment.availability),
        )
        .filter(Appointment.id == appointment_id)
        .first()
    )
    if not appt:
        raise HTTPException(status_code=404, detail="Agendamento não encontrado")
    if appt.status == "cancelado":
        raise HTTPException(status_code=400, detail="Agendamento já está cancelado")

    appt.status = "cancelado"
    appt.availability.is_available = True
    db.commit()
    db.refresh(appt)
    return appt
