from pydantic import BaseModel, field_validator
from datetime import date, time, datetime
from typing import Optional, List
import re


# ── Specialty ──────────────────────────────────────────────
class SpecialtyBase(BaseModel):
    name: str
    description: Optional[str] = None


class SpecialtyOut(SpecialtyBase):
    id: int

    class Config:
        from_attributes = True


# ── Professional ───────────────────────────────────────────
class ProfessionalBase(BaseModel):
    name: str
    crm: str
    email: Optional[str] = None
    specialty_id: int


class ProfessionalOut(BaseModel):
    id: int
    name: str
    crm: str
    email: Optional[str] = None
    specialty: SpecialtyOut

    class Config:
        from_attributes = True


# ── Availability ───────────────────────────────────────────
class AvailabilityOut(BaseModel):
    id: int
    date: date
    time_slot: time
    is_available: bool

    class Config:
        from_attributes = True


# ── Appointment ────────────────────────────────────────────
class AppointmentCreate(BaseModel):
    patient_name: str
    cpf: str
    professional_id: int
    availability_id: int

    @field_validator("cpf")
    @classmethod
    def validate_cpf(cls, v: str) -> str:
        digits = re.sub(r"\D", "", v)
        if len(digits) != 11:
            raise ValueError("CPF deve conter 11 dígitos")
        return f"{digits[:3]}.{digits[3:6]}.{digits[6:9]}-{digits[9:]}"


class AppointmentOut(BaseModel):
    id: int
    patient_name: str
    cpf: str
    status: str
    created_at: datetime
    professional: ProfessionalOut
    availability: AvailabilityOut

    class Config:
        from_attributes = True
