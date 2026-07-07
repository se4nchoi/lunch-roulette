"""
Pydantic schemas for API request/response validation.

These are intentionally separate from SQLAlchemy models so we can
shape API output independently of the DB schema.
"""

from pydantic import BaseModel, ConfigDict


class ReviewSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    author: str | None
    text: str | None
    rating: float | None


class AICacheSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    summary: str | None
    positives: list[str]
    negatives: list[str]
    cuisine_tags: list[str]
    confidence: float | None


class RestaurantBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    cuisine: str | None
    address: str | None
    phone: str | None
    website: str | None
    latitude: float | None
    longitude: float | None
    rating: float | None
    review_count: int
    price_tier: int | None
    photo_urls: list[str]
    is_open: bool | None


class RestaurantSummary(RestaurantBase):
    """Lightweight shape used in list responses."""

    walking_distance_m: int | None = None
    walking_time_min: int | None = None
    recommendation_score: float | None = None


class RestaurantDetail(RestaurantBase):
    """Full shape used in detail responses."""

    opening_hours: str | None
    reviews: list[ReviewSchema] = []
    ai_summary: AICacheSchema | None = None
    walking_distance_m: int | None = None
    walking_time_min: int | None = None
    recommendation_score: float | None = None


class SearchParams(BaseModel):
    lat: float
    lng: float
    radius: int = 500          # metres
    cuisine: str | None = None
    price_tier: int | None = None
    open_now: bool = False
    min_rating: float | None = None
    provider: str = "stub"


class SearchResponse(BaseModel):
    restaurants: list[RestaurantSummary]
    total: int
    provider: str
