
from .image_engine import generate_image


async def generate_anime(prompt: str):
    anime_prompt = (
        "High quality original anime artwork, "
        "detailed characters, cinematic composition: "
        + prompt
    )

    return await generate_image(anime_prompt)
