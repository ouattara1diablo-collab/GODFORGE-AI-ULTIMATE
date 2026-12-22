
def generate_mission_plan(prompt: str):
    return {
        "main_missions": [
            {
                "name": "The Beginning",
                "description": prompt,
                "type": "main"
            }
        ],
        "side_missions": [
            {
                "name": "Explore the World",
                "type": "side"
            }
        ],
        "boss_missions": [
            {
                "name": "Final Boss",
                "type": "boss"
            }
        ],
        "progression": True
    }
