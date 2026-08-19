from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import specialties, professionals, appointments
from seed import seed

# Cria tabelas ao iniciar
Base.metadata.create_all(bind=engine)

# Popula com dados iniciais
seed()

app = FastAPI(
    title="Clínica Saúde — API",
    description="API para gerenciamento de agendamentos da Clínica Saúde.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(specialties.router)
app.include_router(professionals.router)
app.include_router(appointments.router)


@app.get("/", tags=["Root"])
def root():
    return {"message": "Bem-vindo à API da Clínica Saúde 🏥"}
