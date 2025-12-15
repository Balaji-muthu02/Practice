Clear FastAPI backend (simple)

How to use:

1. Edit `clear_backend/database.py` and set `DATABASE_URL` to your Postgres connection.

2. From the `Fastapi/farm-pick` folder run:

```bash
python -m uvicorn clear_backend.main:app --reload
```

3. Open `http://127.0.0.1:8000/docs` to explore endpoints.

Notes:
- This scaffold provides one file per table (models, schemas, routers).
- Authentication endpoints are placeholders — implement JWT for production.
