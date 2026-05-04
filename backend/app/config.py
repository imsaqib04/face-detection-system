from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List


class Settings(BaseSettings):
    APP_NAME: str = "Face Detection Streaming System"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    DATABASE_URL: str = "postgresql+asyncpg://faceuser:facepassword@db:5432/face_detection"

    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://frontend:3000"]
    MAX_FRAME_SIZE_BYTES: int = 5_242_880
    RATE_LIMIT_PER_MINUTE: int = 60

    WS_MAX_CONNECTIONS: int = 10
    FRAME_QUALITY: int = 85

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
