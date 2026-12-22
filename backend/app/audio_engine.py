
import os
import httpx


async def generate_audio(prompt: str):
    api_key = os.getenv("FAL_API_KEY")

    if not api_key:
        return {
            "status": "not_configured",
            "prompt": prompt
        }

    return {
        "status": "provider_ready",
        "provider": "fal",
        "prompt": prompt
    }
