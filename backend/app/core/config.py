"""Application configuration using pydantic-settings."""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # App
    APP_NAME: str = "Side Hustle Radar"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/sidehustleradar"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # JWT Authentication
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # External APIs
    RPO_API_URL: str = "https://rpo.statistics.sk/rpo/api"
    FINSTAT_API_KEY: str = ""

    # Scoring weights (configurable)
    WEIGHT_DEMAND: float = 0.30
    WEIGHT_COMPETITION: float = 0.25
    WEIGHT_PROFITABILITY: float = 0.25
    WEIGHT_TREND: float = 0.15
    WEIGHT_BARRIERS: float = 0.05

    # Subscription tiers pricing (EUR)
    PRICE_FREE: float = 0.0
    PRICE_STARTER: float = 9.90
    PRICE_PRO: float = 24.90
    PRICE_BUSINESS: float = 99.0

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


settings = get_settings()
