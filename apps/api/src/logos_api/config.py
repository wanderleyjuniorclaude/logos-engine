from functools import lru_cache

from pydantic import AnyUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="LOGOS_",
        extra="ignore",
    )

    env: str = "local"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    database_url: AnyUrl = Field(
        default="postgresql://logos:logos@localhost:5432/logos"
    )

    @property
    def debug(self) -> bool:
        return self.env in {"local", "development", "test"}


@lru_cache
def get_settings() -> Settings:
    return Settings()
