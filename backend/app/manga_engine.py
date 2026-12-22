
from .image_engine import generate_image


async def generate_manga(prompt: str):
    manga_prompt = (
        "Original manga comic illustration, "
        "professional ink work, expressive characters, "
        "detailed panels: " + prompt
    )

    return await generate_image(manga_prompt)
