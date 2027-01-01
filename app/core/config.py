
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent

TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


class Settings(BaseSettings):

    APP_NAME: str = "LocalBiz AI"
    APP_VERSION: str = "0.1.0"

    DATABASE_URL: str

    TEST_DATABASE_URL: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

APP_NAME = settings.APP_NAME
APP_VERSION = settings.APP_VERSION
