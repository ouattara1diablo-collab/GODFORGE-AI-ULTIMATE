
from typing import Dict


CREATIVE_ENGINES = {
    "image": ["openai", "google", "replicate", "fal", "stability"],
    "video": ["google", "replicate", "fal", "runway", "openai"],
    "anime": ["replicate", "fal", "google", "openai", "stability"],
    "manga": ["openai", "google", "replicate", "fal", "stability"],
    "audio": ["elevenlabs", "openai", "replicate", "fal", "google"],
    "story": ["openai", "anthropic", "google", "mistral", "meta"]
}

GAME_ENGINES = [
    "unreal",
    "unity",
    "godot",
    "cocos",
    "defold"
]


def detect_category(prompt: str) -> str:
    text = prompt.lower()

    keywords = {
        "game": ["jeu", "game", "jeu vidéo", "rpg", "combat"],
        "image": ["image", "photo", "illustration", "dessin"],
        "video": ["vidéo", "video", "film", "cinématique"],
        "anime": ["animé", "anime", "animation"],
        "manga": ["manga", "webtoon", "bande dessinée"],
        "audio": ["musique", "son", "voix", "chanson"],
        "story": ["histoire", "scénario", "roman"]
    }

    for category, words in keywords.items():
        if any(word in text for word in words):
            return category

    return "auto"


def select_engines(category: str) -> Dict:
    if category == "game":
        return {
            "type": "game",
            "engines": GAME_ENGINES
        }

    return {
        "type": category,
        "engines": CREATIVE_ENGINES.get(category, [])
    }
