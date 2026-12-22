
from .prompt_engine import analyze_prompt
from .godot_generator import create_godot_project


async def generate_game(prompt: str):
    analysis = analyze_prompt(prompt)

    return await create_godot_project(
        prompt=prompt,
        platform="android",
        quality="mobile_3d"
    )
