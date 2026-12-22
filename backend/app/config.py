
import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "GODFORGE AI ULTIMATE"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    OPENAI_API_KEY: str = ""
    GOOGLE_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    REPLICATE_API_TOKEN: str = ""
    FAL_API_KEY: str = ""

    DATABASE_URL: str = "sqlite:///./godforge.db"

    GENERATED_DIR: str = "generated"
    MAX_GENERATION_JOBS: int = 3

    MODEL_CONFIG = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
