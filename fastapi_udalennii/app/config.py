from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    DATABASE_URL: str = Field(
        default="postgresql://asx:asxAdmin1@192.168.0.111:5432/mydb"
    )
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    LOG_LEVEL: str = "INFO"  # <--- добавляем сюда

    class Config:
        env_file = ".env"

settings = Settings()
