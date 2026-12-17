from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, field_validator

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[1] / '.env',
        extra='ignore',
    )
    database_url: str
    jwt_secret: str = Field(min_length=32)
    access_token_minutes: int = Field(default=30, ge=1, le=1440)
    database_pool_size: int = Field(default=5, ge=1, le=50)
    database_max_overflow: int = Field(default=10, ge=0, le=100)
    database_pool_timeout_seconds: int = Field(default=30, ge=1, le=300)
    database_pool_recycle_seconds: int = Field(default=1800, ge=60, le=86400)
    database_connect_timeout_seconds: int = Field(default=10, ge=1, le=120)
    cors_origins: list[str] = ['http://localhost:5173']
    llm_api_key: str = ''
    llm_base_url: str = 'https://api.groq.com/openai/v1'
    llm_model: str = 'openai/gpt-oss-120b'

    @field_validator('jwt_secret')
    @classmethod
    def secret_is_configured(cls, value):
        if value.startswith('REPLACE_'):
            raise ValueError('Generate a random JWT_SECRET before starting')
        return value

settings = Settings()
