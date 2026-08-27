# Database

SQLAlchemy models live in `backend/app/models.py`. The initial Alembic revision
creates the manufacturing entities and their foreign keys. `python seed.py` is
idempotent and creates the connected AeroTech/X200 demonstration story plus a
second customer for segregation checks.
