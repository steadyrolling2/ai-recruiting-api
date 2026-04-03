from fastapi import FastAPI
from app.config import settings
from app.routes import health, recruiting

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Recruiting API for resume parsing, candidate scoring, and outreach generation.",
)

app.include_router(health.router)
app.include_router(recruiting.router, prefix="/api/v1", tags=["recruiting"])
