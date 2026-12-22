
import os


PROVIDERS = {
    "openai": {
        "environment_key": "OPENAI_API_KEY",
        "configured": bool(os.getenv("OPENAI_API_KEY"))
    },
    "google": {
        "environment_key": "GOOGLE_API_KEY",
        "configured": bool(os.getenv("GOOGLE_API_KEY"))
    },
    "anthropic": {
        "environment_key": "ANTHROPIC_API_KEY",
        "configured": bool(os.getenv("ANTHROPIC_API_KEY"))
    },
    "replicate": {
        "environment_key": "REPLICATE_API_TOKEN",
        "configured": bool(os.getenv("REPLICATE_API_TOKEN"))
    },
    "fal": {
        "environment_key": "FAL_API_KEY",
        "configured": bool(os.getenv("FAL_API_KEY"))
    },
    "stability": {
        "environment_key": "STABILITY_API_KEY",
        "configured": bool(os.getenv("STABILITY_API_KEY"))
    },
    "runway": {
        "environment_key": "RUNWAY_API_KEY",
        "configured": bool(os.getenv("RUNWAY_API_KEY"))
    },
    "elevenlabs": {
        "environment_key": "ELEVENLABS_API_KEY",
        "configured": bool(os.getenv("ELEVENLABS_API_KEY"))
    }
}


def get_provider_status():
    return {
        name: {
            "configured": details["configured"]
        }
        for name, details in PROVIDERS.items()
    }


def is_provider_ready(name: str) -> bool:
    provider = PROVIDERS.get(name)
    return bool(provider and provider["configured"])
