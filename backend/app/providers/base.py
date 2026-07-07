"""
Provider interface for Lunch Roulette.

Every data source (Naver, Kakao, Google, Yelp, …) implements
RestaurantProvider. The application layer never imports from
concrete provider modules — it only uses this interface.
"""

from typing import Protocol, runtime_checkable

from app.schemas.restaurant import RestaurantDetail, RestaurantSummary, SearchParams


@runtime_checkable
class RestaurantProvider(Protocol):
    """Abstract interface all providers must satisfy."""

    async def search_restaurants(self, params: SearchParams) -> list[RestaurantSummary]:
        """Return a list of restaurants matching the search params."""
        ...

    async def get_restaurant(self, provider_id: str) -> RestaurantDetail | None:
        """Return full details for a single restaurant, or None if not found."""
        ...

    async def get_reviews(self, provider_id: str, limit: int = 10) -> list[dict]:
        """Return raw review dicts for a restaurant (mapped by callers)."""
        ...
