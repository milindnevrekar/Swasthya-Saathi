from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    secret_key: str
    database_url: str
    frontend_origin: str = "http://localhost:5173"
    cookie_secure: bool = False
    access_token_minutes: int = 30
    rate_limit_per_minute: int = 60

    model_config = SettingsConfigDict(
        env_file="../.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
