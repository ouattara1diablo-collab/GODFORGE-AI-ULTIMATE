
import os
import shutil
import subprocess


def build_android_apk(project_path: str):
    godot = shutil.which("godot") or shutil.which("godot4")

    if not godot:
        return {
            "status": "error",
            "message": "Godot 4 doit être installé sur le serveur."
        }

    if not os.path.isdir(project_path):
        return {
            "status": "error",
            "message": "Dossier du projet introuvable."
        }

    project_file = os.path.join(project_path, "project.godot")

    if not os.path.isfile(project_file):
        return {
            "status": "error",
            "message": "Projet Godot incomplet : project.godot absent."
        }

    output_path = os.path.join(project_path, "game.apk")

    try:
        result = subprocess.run(
            [
                godot,
                "--headless",
                "--path",
                project_path,
                "--export-debug",
                "Android",
                output_path
            ],
            capture_output=True,
            text=True,
            timeout=900
        )

        if result.returncode == 0 and os.path.isfile(output_path):
            return {
                "status": "success",
                "apk_path": output_path
            }

        return {
            "status": "error",
            "message": result.stderr[-3000:]
        }

    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "message": "La compilation APK a dépassé le délai autorisé."
        }
