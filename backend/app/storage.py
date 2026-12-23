
import os
import json


STORAGE_DIR = "backend/data/projects"


def save_project(project_id: str, project_data: dict):
    os.makedirs(STORAGE_DIR, exist_ok=True)

    file_path = os.path.join(
        STORAGE_DIR,
        f"{project_id}.json"
    )

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            project_data,
            file,
            indent=2,
            ensure_ascii=False
        )

    return file_path


def load_project(project_id: str):
    file_path = os.path.join(
        STORAGE_DIR,
        f"{project_id}.json"
    )

    if not os.path.isfile(file_path):
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def list_projects():
    os.makedirs(STORAGE_DIR, exist_ok=True)

    projects = []

    for filename in os.listdir(STORAGE_DIR):
        if filename.endswith(".json"):
            project_id = filename[:-5]
            project = load_project(project_id)

            if project:
                projects.append(project)

    return projects
