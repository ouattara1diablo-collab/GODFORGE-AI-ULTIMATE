
from datetime import datetime, timezone
from typing import Any, Optional
from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=10000)
    category: str = "game"
    platform: str = "android"
    quality: str = "high"
    engine: str = "auto"


class GenerateResponse(BaseModel):
    job_id: str
    status: str
    message: str


class JobStatus(BaseModel):
    job_id: str
    status: str
    category: str
    prompt: str
    created_at: datetime
    result: Optional[dict[str, Any]] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    status: str
    app: str
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
