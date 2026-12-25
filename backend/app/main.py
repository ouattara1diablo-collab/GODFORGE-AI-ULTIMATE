
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .models import (
    GenerateRequest,
    GenerateResponse,
    HealthResponse,
    JobStatus,
)
from .orchestrator import create_job, get_job, list_jobs, update_job
from .ai import generate_ai_response

app = FastAPI(
    title=settings.app_name,
    description="API centrale de GODFORGE AI ULTIMATE",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

ENGINES = ["auto", "godot", "unreal", "unity", "cocos", "defold"]


@app.get("/")
def home():
    return {
        "app": settings.app_name,
        "status": "online",
        "message": "GODFORGE AI ULTIMATE est prêt.",
        "documentation": "/docs",
    }


@app.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(status="online", app=settings.app_name)


@app.get("/engines")
def engines():
    return {"engines": ENGINES, "default": "auto"}


@app.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest):
    job = create_job(request)

    update_job(job["job_id"], "running")

    try:
        result = await generate_ai_response(
            description=request.prompt,
            category=request.category,
            platform=request.platform,
            quality=request.quality,
        )

        update_job(
            job["job_id"],
            "completed",
            result=result,
        )

        return GenerateResponse(
            job_id=job["job_id"],
            status="completed",
            message=result["response"],
        )

    except Exception as error:
        update_job(
            job["job_id"],
            "failed",
            error=str(error),
        )

        raise HTTPException(
            status_code=502,
            detail=f"Échec du moteur IA : {error}",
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
