
from datetime import datetime, timezone
from threading import Lock
from uuid import uuid4
from typing import Any

from .models import GenerateRequest

JOBS: dict[str, dict[str, Any]] = {}
JOBS_LOCK = Lock()


def create_job(request: GenerateRequest) -> dict[str, Any]:
    job_id = str(uuid4())

    job = {
        "job_id": job_id,
        "status": "queued",
        "category": request.category,
        "prompt": request.prompt,
        "platform": request.platform,
        "quality": request.quality,
        "engine": request.engine,
        "created_at": datetime.now(timezone.utc),
        "result": None,
        "error": None,
    }

    with JOBS_LOCK:
        JOBS[job_id] = job

    return job


def get_job(job_id: str) -> dict[str, Any] | None:
    with JOBS_LOCK:
        return JOBS.get(job_id)


def update_job(
    job_id: str,
    status: str,
    result: dict[str, Any] | None = None,
    error: str | None = None,
) -> dict[str, Any] | None:
    with JOBS_LOCK:
        job = JOBS.get(job_id)

        if job is None:
            return None

        job["status"] = status
        job["result"] = result
        job["error"] = error

        return job


def list_jobs() -> list[dict[str, Any]]:
    with JOBS_LOCK:
        return list(JOBS.values())
