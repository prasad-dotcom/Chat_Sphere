from pydantic_settings import BaseSettings
from typing import List
import json


class Settings(BaseSettings):
    APP_NAME: str
    ENVIRONMENT: str

    DATABASE_URL: str
    SYNC_DATABASE_URL: str

    REDIS_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int

    BACKEND_CORS_ORIGINS: List[str]

    STRIPE_SECRET_KEY: str
    STRIPE_WEBHOOK_SECRET: str
    STRIPE_PRO_PRICE_ID: str

    MAX_FILE_SIZE_MB: int
    UPLOAD_DIR: str


    class Config:
        env_file = ".env"
        case_sensitive = True

    @classmethod
    def __get_validators__(cls):
        yield from super().__get_validators__()

    @classmethod
    def validate_cors_origins(cls, value):
        if isinstance(value, str):
            try:
                return json.loads(value)
            except Exception:
                return [i.strip() for i in value.split(",") if i.strip()]
        return value

    # Pydantic v2 field validator
    from pydantic import field_validator
    @field_validator('BACKEND_CORS_ORIGINS', mode='before')
    def parse_cors_origins(cls, v):
        return cls.validate_cors_origins(v)

settings = Settings()
