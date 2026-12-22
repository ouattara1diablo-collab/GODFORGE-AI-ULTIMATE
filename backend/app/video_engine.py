
import os
import httpx


async def generate_video(prompt: str):
    api_key = os.getenv("FAL_API_KEY")

    if not api_key:
        return {
            "status": "not_configured",
            "message": "Video provider not configured.",
            "prompt": prompt
        }

    return {
        "status": "provider_ready",
        "provider": "fal",
        "message": "Connect a compatible video model endpoint.",
        "prompt": prompt
    }
