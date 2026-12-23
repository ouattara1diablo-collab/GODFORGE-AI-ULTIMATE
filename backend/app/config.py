
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "GODFORGE AI ULTIMATE"
    environment: str = "development"
    debug: bool = True

    openai_api_key: str = ""
    google_api_key: str = ""
    anthropic_api_key: str = ""
    replicate_api_token: str = ""
    fal_api_key: str = ""

    database_url: str = "sqlite:///./godforge.db"
    generated_dir: str = "generated"
    max_jobs: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


settings = Settings()
