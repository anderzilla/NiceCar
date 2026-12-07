from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuração base do scaffold da API central."""

    model_config = SettingsConfigDict(env_prefix="NICECAR_", extra="ignore")

    env: str = "local"
    app_name: str = "Nice Car API"
    app_version: str = "0.1.0"


settings = Settings()
