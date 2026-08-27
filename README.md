# FactoryIQ — Manufacturing Excellence Portal

Assessment-ready Angular and FastAPI application for connected manufacturing
visibility. The seeded AeroTech/X200 story links programs, milestones, work
orders, production, quality, suppliers, shipments and service.

## Run locally

Prerequisites: Python 3.11+, Node.js 18+, npm, and PostgreSQL (or Docker).

```bash
docker compose up -d
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload
```

In another terminal:

```bash
cd frontend
npm install
npm start
```

Open http://localhost:4200. API documentation is at http://localhost:8000/docs.
The demo session uses `demo@aerotech.example` and customer-scoped API queries.

## Project layout

- `frontend/` — standalone Angular shell, responsive executive dashboard,
  portfolio table and traceability-focused program detail.
- `backend/` — typed FastAPI routers, SQLAlchemy models, Alembic migration and
  repeatable seed.
- `docs/` — architecture, database, API and demo walkthrough.
