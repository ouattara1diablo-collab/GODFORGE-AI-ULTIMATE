
import os
import uuid
import json


def create_asset_directory(project_id: str):
    directory = os.path.join(
        "generated",
        project_id,
        "assets"
    )
    os.makedirs(directory, exist_ok=True)
    return directory


def create_asset_manifest(prompt: str, project_id: str):
    directory = create_asset_directory(project_id)

    assets = {
        "project_id": project_id,
        "characters": [],
        "environments": [],
        "textures": [],
        "animations": [],
        "sounds": [],
        "effects": [],
        "original_prompt": prompt
    }

    manifest = os.path.join(
        directory,
        "asset_manifest.json"
    )

    with open(manifest, "w", encoding="utf-8") as file:
        json.dump(assets, file, indent=2)

    return {
        "status": "initialized",
        "asset_id": str(uuid.uuid4()),
        "directory": directory,
        "manifest": manifest
    }
