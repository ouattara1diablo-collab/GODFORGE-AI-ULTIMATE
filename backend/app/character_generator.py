
def generate_character_plan(prompt: str):
    return {
        "name": "Main Hero",
        "description": prompt,
        "type": "3D",
        "attributes": {
            "health": 100,
            "strength": 10,
            "speed": 8
        },
        "animations": [
            "idle",
            "walk",
            "run",
            "jump",
            "attack",
            "hurt",
            "death"
        ],
        "mobile_optimized": True
    }
