
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .models import (
    GenerateRequest,
    GenerateResponse,
    HealthResponse,
    JobStatus,
)
from .orchestrator import create_job, get_job, list_jobs


app = FastAPI(
    title=settings.app_name,
    description="API centrale de GODFORGE AI ULTIMATE",
    version="1.0.0",
    debug=settings.debug,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


ENGINES = [
    "auto",
    "godot",
    "unreal",
    "unity",
    "cocos",
    "defold",
]


@app.get("/")
def home():
    return {
        "app": settings.app_name,
        "status": "online",
        "message": "Bienvenue sur GODFORGE AI ULTIMATE",
        "documentation": "/docs",
    }


@app.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(
        status="online",
        app=settings.app_name,
    )


@app.get("/engines")
def engines():
    return {
        "engines": ENGINES,
        "default": "auto",
    }


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest):
    if request.category not in {
        "game",
        "image",
        "video",
        "anime",
        "manga",
        "story",
        "audio",
    }:
        raise HTTPException(
            status_code=400,
            detail="Catégorie de création non prise en charge.",
        )

    job = create_job(request)

    return GenerateResponse(
        job_id=job["job_id"],
        status=job["status"],
        message=(
            "Demande reçue. Le travail est enregistré "
            "et attend son moteur de génération."
        ),
    )


@app.get("/jobs")
def jobs():
    return {"jobs": list_jobs()}


@app.get("/jobs/{job_id}", response_model=JobStatus)
def job_status(job_id: str):
    job = get_job(job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Travail introuvable.",
        )

    return job
