from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.api.routes import router
from app.infrastructure.mock_repository import MockLeadRepository
from app.infrastructure.fake_email_service import FakeEmailService

app = FastAPI(title="Leads API - Mocked")

# Create singletons for repository and email service
repo = MockLeadRepository()
email_service = FakeEmailService()


@app.on_event("startup")
def startup_event():
    # ensure data is seeded (MockLeadRepository seeds in constructor)
    print("Starting Leads API (mock). Loaded leads:", len(repo.get_all()))


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(router, prefix="/api/v1")

# Expose singletons for dependency injection in routes module
app.state.repo = repo
app.state.email_service = email_service

# Serve frontend static files (if folder exists)
frontend_path = Path(__file__).resolve().parent.parent / "frontend"
if frontend_path.exists():
    app.mount("/", StaticFiles(directory=str(frontend_path), html=True), name="frontend")
else:
    print(f"Warning: frontend folder not found at {frontend_path}")

# Allow CORS during development so frontend hosted on another origin can call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # adjust in production to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
