from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    app_env: str = "development"
    app_port: int = 8000

    database_url: str = "sqlite+aiosqlite:///./lunch_roulette.db"

    cors_origins: str = "http://localhost:3000"

    # Provider
    restaurant_provider: str = "stub"  # "naver" | "kakao" | "stub"
    naver_client_id: str = ""
    naver_client_secret: str = ""
    kakao_rest_api_key: str = ""

    # AI
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    openai_model: str = "gpt-4o-mini"
    ai_enabled: bool = False

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",")]


settings = Settings()
