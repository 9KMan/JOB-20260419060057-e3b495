from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    APP_NAME: str = "Multi-Agent AI Technical Oversight"
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/oversight"
    ANTHROPIC_API_KEY: Optional[str] = None
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()