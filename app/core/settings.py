"""Application settings loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Immutable application configuration sourced from .env."""

    app_name: str = "Cover Letter AI"
    app_version: str = "1.0.0"
    debug: bool = False
    log_level: str = "INFO"
    templates_dir: str = str(Path(__file__).resolve().parent.parent / "templates")
    default_tone: str = "professional"
    top_n_keywords: int = 10

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "frozen": True,
    }


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached, immutable Settings instance."""
    return Settings()
