
import os
import uuid
import json


def create_project_files(prompt: str, platform: str):
    project_id = str(uuid.uuid4())
    project_dir = os.path.join(
        "generated", project_id
    )

    os.makedirs(project_dir, exist_ok=True)

    project_config = {
        "application": "GODFORGE GENERATED GAME",
        "platform": platform,
        "renderer": "gl_compatibility",
        "prompt": prompt
    }

    with open(
        os.path.join(project_dir, "project.json"),
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(project_config, file, indent=2)

    return {
        "project_id": project_id,
        "project_dir": project_dir,
        "status": "project_created"
    }


async def create_godot_project(
    prompt: str,
    platform: str = "android",
    quality: str = "mobile_3d"
):
    result = create_project_files(prompt, platform)

    return {
        **result,
        "quality": quality,
        "message": "Project structure created. Game assets and gameplay still need generation."
    }
