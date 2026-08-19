# 🏥 Clínica Saúde — Sistema de Agendamento

Sistema completo de agendamento de consultas e exames com:
- **Frontend** em HTML/CSS/JavaScript (Nginx)
- **Backend** em Python + FastAPI
- **Banco de dados** PostgreSQL
- **Infraestrutura** via Docker Compose

---

## 🚀 Como executar

### Pré-requisitos
- [Docker](https://www.docker.com/get-started) instalado
- [Docker Compose](https://docs.docker.com/compose/install/) instalado

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/clinica-saude.git
cd clinica-saude
```

### 2. Suba os containers

```bash
docker compose up --build
```

Aguarde até ver a mensagem `Uvicorn running on http://0.0.0.0:8000`.

### 3. Acesse a aplicação

| Serviço | URL |
|---|---|
| **Frontend** (interface do usuário) | http://localhost:3000 |
| **API Docs** (Swagger interativo) | http://localhost:8000/docs |
| **API ReDoc** | http://localhost:8000/redoc |

---

## 🗂️ Estrutura do Projeto

```
clinica-saude/
├── docker-compose.yml          # Orquestração dos containers
├── .gitignore
├── README.md
│
├── backend/                    # API FastAPI
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py                 # Entrypoint + CORS + routers
│   ├── database.py             # Conexão SQLAlchemy
│   ├── models.py               # Modelos ORM
│   ├── schemas.py              # Schemas Pydantic
│   ├── seed.py                 # Dados iniciais
│   └── routers/
│       ├── specialties.py      # GET /specialties/
│       ├── professionals.py    # GET /professionals/
│       └── appointments.py     # CRUD agendamentos
│
└── frontend/                   # Interface web
    ├── Dockerfile
    ├── nginx.conf
    ├── index.html
    ├── css/style.css
    └── js/app.js
```

---

## 📡 Endpoints da API

### Especialidades
| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/specialties/` | Lista todas as especialidades |

### Profissionais
| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/professionals/` | Lista profissionais (filtro por `specialty_id` ou `name`) |
| `GET` | `/professionals/{id}` | Busca profissional por ID |

### Agendamentos
| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/appointments/availability/{prof_id}` | Horários disponíveis de um profissional |
| `POST` | `/appointments/` | Cria novo agendamento |
| `GET` | `/appointments/search?cpf=XXX&name=YYY` | Consulta agendamentos por CPF e/ou nome do paciente |
| `PATCH` | `/appointments/{id}/cancel` | Cancela um agendamento |

---

## 💾 Banco de Dados

O PostgreSQL é gerenciado automaticamente pelo Docker. Os dados ficam em um volume persistente (`postgres_data`).

**Dados gerados no seed (automaticamente):**
- 5 especialidades
- 6 profissionais
- Horários disponíveis para os próximos 14 dias úteis

---

## 🛑 Parar a aplicação

```bash
docker compose down
```

Para **apagar os dados** do banco também:

```bash
docker compose down -v
```

---

## 🧪 Testando a API manualmente

Acesse **http://localhost:8000/docs** para usar o Swagger UI interativo.

Exemplo de curl:

```bash
# Listar especialidades
curl http://localhost:8000/specialties/

# Profissionais de Cardiologia (id=2)
curl "http://localhost:8000/professionals/?specialty_id=2"

# Agendar consulta
curl -X POST http://localhost:8000/appointments/ \
  -H "Content-Type: application/json" \
  -d '{"patient_name":"João Silva","cpf":"123.456.789-09","professional_id":1,"availability_id":3}'
```

---

## 📋 Funcionalidades

- ✅ Selecionar especialidade e profissional
- ✅ Visualizar datas/horários disponíveis
- ✅ Preencher nome e CPF para agendar
- ✅ Consultar agendamentos por CPF e/ou nome do paciente
- ✅ Cancelar agendamento com liberação automática do horário
- ✅ Armazenamento em banco PostgreSQL
- ✅ API documentada automaticamente (Swagger/ReDoc)
- ✅ Dados iniciais populados automaticamente

---

## 🏗️ Tecnologias

| Camada | Tecnologia |
|---|---|
| Frontend | HTML5, CSS3, JavaScript (Vanilla) |
| Servidor web | Nginx (Alpine) |
| Backend | Python 3.12 + FastAPI |
| ORM | SQLAlchemy 2.0 |
| Banco de dados | PostgreSQL 16 |
| Containers | Docker + Docker Compose |
