from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Trade Opportunities API"
    debug: bool = False

    # Security
    api_key: str = "changeme"
    api_key_header_name: str = "X-API-Key"
    allow_guest_auth: bool = False

    # Rate limiting
    rate_limit_requests: int = 5
    rate_limit_window_seconds: int = 60

    # Session
    session_cookie_name: str = "session_id"

    # Integrations
    gemini_api_key: str = ""
    gemini_model: str = "gemini-1.5-flash"
    max_news_items: int = 8

    # CORS
    allowed_origins: str = "*"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
