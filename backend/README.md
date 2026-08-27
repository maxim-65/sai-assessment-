# FactoryIQ backend

Run from `backend`:

```bash
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload
```

Interactive OpenAPI docs are available at `/docs`. All resources have generic
list/detail/create endpoints under `/api/{entity}` (for example
`/api/programs`), plus `/api/dashboard`, `/api/search`, `/api/health`, and
`/api/auth/demo`. Set `X-Demo-User: demo@aerotech.example` to scope customer
resources.
