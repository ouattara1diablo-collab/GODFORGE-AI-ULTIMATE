
import uuid
from .prompt_engine import (
    analyze_prompt,
    create_generation_plan
)

JOBS = {}


def start_generation(prompt: str, category: str = "auto"):
    analysis = analyze_prompt(prompt)

    if category != "auto":
        analysis["category"] = category

    job_id = str(uuid.uuid4())

    JOBS[job_id] = {
        "job_id": job_id,
        "status": "queued",
        "progress": 0,
        "prompt": prompt,
        "analysis": analysis,
        "plan": create_generation_plan(analysis),
        "outputs": []
    }

    return JOBS[job_id]


def get_generation_status(job_id: str):
    return JOBS.get(job_id)


def list_generations():
    return list(JOBS.values())
