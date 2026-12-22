
from pydantic import BaseModel, Field
from typing import Optional, Literal


class GenerationRequest(BaseModel):
    prompt: str = Field(min_length=5, max_length=10000)
    category: Literal[
        "game", "image", "video", "anime",
        "manga", "audio", "story", "auto"
    ] = "auto"
    platform: str = "android"
    quality: str = "high"
    engine: str = "auto"


class GenerationResponse(BaseModel):
    job_id: str
    status: str
    message: str
    category: str
    selected_engine: Optional[str] = None


class JobStatus(BaseModel):
    job_id: str
    status: str
    progress: int = 0
    message: str = ""


class EngineInfo(BaseModel):
    name: str
    category: str
    available: bool
    description: str
