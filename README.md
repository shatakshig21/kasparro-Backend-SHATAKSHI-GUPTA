# Kasparro Backend & ETL Assignment

This project implements a backend ETL system and API for the Kasparro engineering assignment.

The system ingests data from multiple sources, normalizes it, stores it in PostgreSQL, and exposes APIs for querying and monitoring.

---

## 🧱 Tech Stack

- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker & Docker Compose
- Pydantic
- Pandas

---

## 📁 Project Structure

kasparro-backend-etl/
│
├── app/
│ ├── api/ # API routes
│ ├── ingestion/ # ETL pipeline
│ ├── core/ # DB & config
│ ├── schemas/ # Pydantic models
│
├── data/ # CSV source
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── Makefile
└── README.md


---

## ⚙️ Features Implemented

### ✅ ETL Pipeline
- API ingestion (JSONPlaceholder)
- CSV ingestion
- Deduplication
- Normalization
- Incremental-safe processing

### ✅ Database
- Raw tables
- Normalized table
- ETL run tracking
- PostgreSQL via Docker

### ✅ API Endpoints
| Endpoint | Description |
|--------|-------------|
| `/health` | Health check |
| `/data` | Paginated normalized data |
| `/stats` | ETL statistics |

### ✅ Dockerized Setup
- API + DB containers
- Environment-based configuration
- Ready for deployment

---

## ▶️ Running the Project

### Start services
```bash
docker compose up --build

Run ETL manually
docker compose exec api python -m app.ingestion.runner

API URLs
http://localhost:8000/health
http://localhost:8000/data
http://localhost:8000/stats

🧠 Design Notes

Modular ETL design

Separation of concerns

Idempotent ingestion

Production-ready Docker setup

Clear API contractsgit commit -m "first commit"