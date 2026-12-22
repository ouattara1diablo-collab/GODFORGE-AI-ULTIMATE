
import os
import httpx


async def generate_image(prompt: str):
    api_key = os.getenv("FAL_API_KEY")

    if not api_key:
        return {
            "status": "not_configured",
            "message": "Configure FAL_API_KEY to generate images.",
            "prompt": prompt
        }

    async with httpx.AsyncClient(timeout=120) as client:
        response = await client.post(
            "https://queue.fal.run/fal-ai/flux/dev",
            headers={
                "Authorization": f"Key {api_key}",
                "Content-Type": "application/json"
            },
            json={"prompt": prompt}
        )

        response.raise_for_status()
        return response.json()
