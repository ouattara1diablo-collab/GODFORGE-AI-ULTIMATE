
from datetime import datetime, timezone
from threading import Lock
from uuid import uuid4
from typing import Any

JOBS: dict[str, dict[str, Any]] = {}
JOBS_LOCK = Lock()


def create_job(request) -> dict[str, Any]:
    job_id = str(uuid4())

    job = {
        "job_id": job_id,
        "status": "queued",
        "category": request.category,
        "prompt": request.prompt,
        "platform": request.platform,
        "quality": request.quality,
        "created_at": datetime.now(timezone.utc),
        "result": None,
        "error": None,
    }

    with JOBS_LOCK:
        JOBS[job_id] = job

    return job


def get_job(job_id: str):
    with JOBS_LOCK:
        return JOBS.get(job_id)


def update_job(
    job_id: str,
    status: str,
    result=None,
    error=None,
):
    with JOBS_LOCK:
        job = JOBS.get(job_id)

        if job is None:
            return None

        job["status"] = status

        if result is not None:
            job["result"] = result

        if error is not None:
            job["error"] = error

        return job.copy()


def list_jobs():
    with JOBS_LOCK:
        return [job.copy() for job in JOBS.values()]
