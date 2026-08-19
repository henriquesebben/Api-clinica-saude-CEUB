from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Specialty(Base):
    __tablename__ = "specialties"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(300))

    professionals = relationship("Professional", back_populates="specialty")


class Professional(Base):
    __tablename__ = "professionals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    crm = Column(String(20), unique=True, nullable=False)
    email = Column(String(150))
    specialty_id = Column(Integer, ForeignKey("specialties.id"), nullable=False)

    specialty = relationship("Specialty", back_populates="professionals")
    availabilities = relationship("Availability", back_populates="professional")
    appointments = relationship("Appointment", back_populates="professional")


class Availability(Base):
    __tablename__ = "availabilities"

    id = Column(Integer, primary_key=True, index=True)
    professional_id = Column(Integer, ForeignKey("professionals.id"), nullable=False)
    date = Column(Date, nullable=False)
    time_slot = Column(Time, nullable=False)
    is_available = Column(Boolean, default=True)

    professional = relationship("Professional", back_populates="availabilities")


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String(150), nullable=False)
    cpf = Column(String(14), nullable=False)
    professional_id = Column(Integer, ForeignKey("professionals.id"), nullable=False)
    availability_id = Column(Integer, ForeignKey("availabilities.id"), nullable=False)
    status = Column(String(20), default="ativo")  # ativo, cancelado
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    professional = relationship("Professional", back_populates="appointments")
    availability = relationship("Availability")
