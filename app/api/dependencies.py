"""FastAPI dependency providers (Dependency Injection wiring)."""

from functools import lru_cache

from app.core.settings import Settings, get_settings
from app.services.generator_service import GeneratorService
from app.services.keyword_service import KeywordService
from app.services.scoring_service import ScoringService


@lru_cache(maxsize=1)
def _settings() -> Settings:
    """Return the cached application settings."""
    return get_settings()


@lru_cache(maxsize=1)
def get_keyword_service() -> KeywordService:
    """Provide a singleton KeywordService instance."""
    return KeywordService(settings=_settings())


@lru_cache(maxsize=1)
def get_scoring_service() -> ScoringService:
    """Provide a singleton ScoringService instance."""
    return ScoringService()


@lru_cache(maxsize=1)
def get_generator_service() -> GeneratorService:
    """Provide a singleton GeneratorService instance."""
    return GeneratorService(settings=_settings())
