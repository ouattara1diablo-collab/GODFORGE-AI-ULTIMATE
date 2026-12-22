
from .ai_router import detect_category, select_engines


def analyze_prompt(prompt: str) -> dict:
    if not prompt or len(prompt.strip()) < 5:
        raise ValueError("The prompt is too short.")

    category = detect_category(prompt)

    if category == "auto":
        category = "game" if any(
            word in prompt.lower()
            for word in ["personnage", "monstre", "monde ouvert"]
        ) else "image"

    routing = select_engines(category)

    return {
        "original_prompt": prompt.strip(),
        "category": category,
        "selected_engines": routing["engines"],
        "platform": "android",
        "quality": "high",
        "single_prompt": True
    }


def create_generation_plan(analysis: dict) -> list:
    category = analysis["category"]

    if category == "game":
        return [
            "analyze_game_design",
            "create_story",
            "create_characters",
            "create_environments",
            "create_assets",
            "create_gameplay",
            "optimize_android",
            "build_project",
            "test_project",
            "export_android"
        ]

    return [
        "analyze_request",
        "generate_content",
        "validate_result",
        "save_output"
    ]
