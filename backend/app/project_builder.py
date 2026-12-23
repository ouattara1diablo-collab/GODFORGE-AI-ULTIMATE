
import os
import json
import uuid


def build_project(prompt: str, engine: str = "godot"):
    project_id = str(uuid.uuid4())

    directory = os.path.join("generated", project_id)
    os.makedirs(directory, exist_ok=True)

    project_data = {
        "id": project_id,
        "name": "Godforge Generated Game",
        "prompt": prompt,
        "engine": engine,
        "platform": "android",
        "status": "project_initialized"
    }

    project_file = os.path.join(directory, "project.json")

    with open(project_file, "w", encoding="utf-8") as file:
        json.dump(project_data, file, indent=2, ensure_ascii=False)

    return project_data
