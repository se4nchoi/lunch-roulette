"""Provider registry — resolves the active provider from settings."""

from app.core.config import settings
from app.providers.base import RestaurantProvider
from app.providers.stub import StubProvider

# Future: import NaverProvider, KakaoProvider here in Phase 4


def get_provider() -> RestaurantProvider:
    """Return the configured provider instance. Add new providers here."""
    provider_name = settings.restaurant_provider.lower()

    if provider_name == "stub":
        return StubProvider()

    # Phase 4 additions:
    # if provider_name == "naver":
    #     return NaverProvider(settings.naver_client_id, settings.naver_client_secret)
    # if provider_name == "kakao":
    #     return KakaoProvider(settings.kakao_rest_api_key)

    raise ValueError(f"Unknown provider: '{provider_name}'. Check RESTAURANT_PROVIDER in .env")
