"""Popula o banco com dados iniciais para demonstração."""
from datetime import date, time, timedelta
from database import SessionLocal, engine, Base
from models import Specialty, Professional, Availability

Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()

    if db.query(Specialty).count() > 0:
        print("Banco já populado, pulando seed.")
        db.close()
        return

    # Especialidades
    specialties = [
        Specialty(name="Clínica Geral", description="Atendimento médico geral e preventivo"),
        Specialty(name="Cardiologia", description="Diagnóstico e tratamento de doenças cardíacas"),
        Specialty(name="Dermatologia", description="Cuidados com a pele, cabelo e unhas"),
        Specialty(name="Nutrição", description="Aconselhamento nutricional e dietas terapêuticas"),
        Specialty(name="Ortopedia", description="Tratamento do sistema musculoesquelético"),
    ]
    db.add_all(specialties)
    db.flush()

    # Profissionais
    professionals = [
        Professional(name="Dra. Ana Paula Rodrigues", crm="CRM-DF 12345", email="ana.rodrigues@clinica.com", specialty_id=specialties[0].id),
        Professional(name="Dr. Carlos Eduardo Lima",  crm="CRM-DF 23456", email="carlos.lima@clinica.com",  specialty_id=specialties[1].id),
        Professional(name="Dra. Fernanda Costa",      crm="CRM-DF 34567", email="fernanda.costa@clinica.com", specialty_id=specialties[2].id),
        Professional(name="Dra. Juliana Martins",     crm="CRN-DF 45678", email="juliana.martins@clinica.com", specialty_id=specialties[3].id),
        Professional(name="Dr. Roberto Alves",        crm="CRM-DF 56789", email="roberto.alves@clinica.com", specialty_id=specialties[4].id),
        Professional(name="Dra. Mariana Souza",       crm="CRM-DF 67890", email="mariana.souza@clinica.com", specialty_id=specialties[0].id),
    ]
    db.add_all(professionals)
    db.flush()

    # Disponibilidades (próximos 14 dias, horários comerciais)
    slots = [time(8, 0), time(9, 0), time(10, 0), time(14, 0), time(15, 0), time(16, 0)]
    today = date.today()
    avail_list = []
    for prof in professionals:
        for day_offset in range(1, 15):
            slot_date = today + timedelta(days=day_offset)
            if slot_date.weekday() < 5:  # seg–sex
                for t in slots:
                    avail_list.append(
                        Availability(professional_id=prof.id, date=slot_date, time_slot=t)
                    )
    db.add_all(avail_list)
    db.commit()
    print(f"Seed concluído: {len(avail_list)} horários criados.")
    db.close()


if __name__ == "__main__":
    seed()
