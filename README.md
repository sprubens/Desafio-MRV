# Desafio - Leads API (Mock)

FastAPI-based REST API to manage leads using an in-memory mock repository.

How to run

1. Create a virtual environment and install dependencies (example for Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate; pip install -r requirements.txt
```

2. Run the app with uvicorn:

```powershell
uvicorn app.main:app --reload
```

Open Swagger UI at http://127.0.0.1:8000/docs

Notes

- The app uses a `MockLeadRepository` (in `app/infrastructure/mock_repository.py`) seeded with sample leads.
- Accepting a lead applies a 10% discount when price &gt; 500 and writes an email simulation to `emails.txt` in the project root.
- Endpoints are under `/api/v1/leads`.
