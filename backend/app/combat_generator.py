
def generate_combat_system(prompt: str):
    return {
        "type": "action_combat",
        "description": prompt,
        "mechanics": [
            "light_attack",
            "heavy_attack",
            "dodge",
            "block",
            "special_attack"
        ],
        "enemy_ai": True,
        "boss_fights": True,
        "mobile_controls": True
    }
