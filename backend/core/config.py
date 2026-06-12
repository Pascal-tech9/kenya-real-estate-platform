import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    APP_NAME: str = "Kenya Real Estate Intelligence Platform"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = "sqlite:///./kenya_real_estate.db"
    SECRET_KEY: str = "kenya-real-estate-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    API_V1_PREFIX: str = "/api/v1"
    
    class Config:
        env_file = ".env"


settings = Settings()
