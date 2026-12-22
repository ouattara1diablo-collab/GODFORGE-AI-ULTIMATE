
import os
import httpx


async def generate_story(prompt: str):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return {
            "status": "not_configured",
            "prompt": prompt
        }

    async with httpx.AsyncClient(timeout=90) as client:
        response = await client.post(
            "https://api.openai.com/v1/responses",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": os.getenv(
                    "OPENAI_TEXT_MODEL", "gpt-4.1-mini"
                ),
                "input": prompt
            }
        )

        response.raise_for_status()
        return response.json()
