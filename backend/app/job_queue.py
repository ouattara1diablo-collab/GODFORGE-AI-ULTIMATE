
import uuid
from datetime import datetime, timezone


JOBS = {}


def create_job(prompt: str, category: str):
    job_id = str(uuid.uuid4())

    JOBS[job_id] = {
        "id": job_id,
        "prompt": prompt,
        "category": category,
        "status": "queued",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "result": None,
        "error": None
    }

    return JOBS[job_id]


def get_job(job_id: str):
    return JOBS.get(job_id)


def update_job(job_id: str, status: str, result=None, error=None):
    job = JOBS.get(job_id)

    if not job:
        return None

    job["status"] = status
    job["result"] = result
    job["error"] = error

    return job


def list_jobs():
    return list(JOBS.values())
