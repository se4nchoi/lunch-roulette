"""
Stub provider — returns hardcoded restaurants for local development.

This lets Phase 1–3 work end-to-end without any API keys.
Replace with real providers in Phase 4.
"""

import math

from app.schemas.restaurant import RestaurantDetail, RestaurantSummary, SearchParams

# ---------------------------------------------------------------------------
# Hardcoded seed data (realistic Seoul restaurants)
# ---------------------------------------------------------------------------

_SEED_RESTAURANTS: list[dict] = [
    {
        "id": "stub:1",
        "name": "Gwangjang Market Bindaetteok",
        "cuisine": "Korean",
        "address": "88 Changgyeonggung-ro, Jongno-gu, Seoul",
        "phone": "02-2267-0291",
        "website": None,
        "latitude": 37.5700,
        "longitude": 127.0088,
        "rating": 4.6,
        "review_count": 1420,
        "price_tier": 1,
        "photo_urls": [],
        "is_open": True,
        "opening_hours": "Mon-Sun 09:00-22:00",
    },
    {
        "id": "stub:2",
        "name": "Myeongdong Kyoja",
        "cuisine": "Korean",
        "address": "29 Myeongdong 10-gil, Jung-gu, Seoul",
        "phone": "02-776-5348",
        "website": "https://www.mkfc.co.kr",
        "latitude": 37.5636,
        "longitude": 126.9849,
        "rating": 4.4,
        "review_count": 3850,
        "price_tier": 1,
        "photo_urls": [],
        "is_open": True,
        "opening_hours": "Mon-Sun 10:30-21:30",
    },
    {
        "id": "stub:3",
        "name": "Tosokchon Samgyetang",
        "cuisine": "Korean",
        "address": "5 Jahamun-ro 5-gil, Jongno-gu, Seoul",
        "phone": "02-737-7444",
        "website": None,
        "latitude": 37.5818,
        "longitude": 126.9700,
        "rating": 4.3,
        "review_count": 2100,
        "price_tier": 2,
        "photo_urls": [],
        "is_open": False,
        "opening_hours": "Mon-Sun 10:00-22:00",
    },
    {
        "id": "stub:4",
        "name": "Café Bora",
        "cuisine": "Cafe",
        "address": "Insadong, Jongno-gu, Seoul",
        "phone": None,
        "website": "https://cafebora.com",
        "latitude": 37.5745,
        "longitude": 126.9852,
        "rating": 4.1,
        "review_count": 980,
        "price_tier": 2,
        "photo_urls": [],
        "is_open": True,
        "opening_hours": "Mon-Sun 11:00-21:00",
    },
    {
        "id": "stub:5",
        "name": "Burger B",
        "cuisine": "Western",
        "address": "Itaewon-ro, Yongsan-gu, Seoul",
        "phone": None,
        "website": None,
        "latitude": 37.5344,
        "longitude": 126.9942,
        "rating": 4.0,
        "review_count": 540,
        "price_tier": 2,
        "photo_urls": [],
        "is_open": True,
        "opening_hours": "Mon-Sun 11:30-22:00",
    },
]


def _haversine_m(lat1: float, lng1: float, lat2: float, lng2: float) -> int:
    """Return approximate distance in metres between two GPS coordinates."""
    R = 6_371_000
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lng2 - lng1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return int(R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))


def _walking_time(distance_m: int) -> int:
    """Estimate walking time in minutes at 80 m/min."""
    return max(1, round(distance_m / 80))


def _to_summary(raw: dict, user_lat: float, user_lng: float) -> RestaurantSummary:
    dist = _haversine_m(user_lat, user_lng, raw["latitude"], raw["longitude"])
    return RestaurantSummary(
        **raw,
        walking_distance_m=dist,
        walking_time_min=_walking_time(dist),
    )


# ---------------------------------------------------------------------------
# Stub provider implementation
# ---------------------------------------------------------------------------


class StubProvider:
    """Implements RestaurantProvider with hardcoded data. No API keys needed."""

    async def search_restaurants(self, params: SearchParams) -> list[RestaurantSummary]:
        results = []
        for raw in _SEED_RESTAURANTS:
            dist = _haversine_m(params.lat, params.lng, raw["latitude"], raw["longitude"])
            if dist > params.radius:
                continue
            if params.cuisine and params.cuisine.lower() != "all" and raw["cuisine"].lower() != params.cuisine.lower():
                continue
            if params.price_tier and raw["price_tier"] != params.price_tier:
                continue
            if params.open_now and not raw["is_open"]:
                continue
            if params.min_rating and (raw["rating"] or 0) < params.min_rating:
                continue
            results.append(_to_summary(raw, params.lat, params.lng))
        return results

    async def get_restaurant(self, provider_id: str) -> RestaurantDetail | None:
        full_id = f"stub:{provider_id}" if not provider_id.startswith("stub:") else provider_id
        for raw in _SEED_RESTAURANTS:
            if raw["id"] == full_id:
                dist = _haversine_m(37.5665, 126.9780, raw["latitude"], raw["longitude"])
                return RestaurantDetail(
                    **raw,
                    reviews=[],
                    walking_distance_m=dist,
                    walking_time_min=_walking_time(dist),
                )
        return None

    async def get_reviews(self, provider_id: str, limit: int = 10) -> list[dict]:
        # Stub reviews — replace in Phase 4
        return [
            {"author": "Kim Minjun", "text": "Absolutely loved the portions and the owner was very kind!", "rating": 5.0},
            {"author": "Lee Sooyeon", "text": "Queue was long at lunch but totally worth it.", "rating": 4.0},
            {"author": "Park Jiwoo", "text": "Parking is really difficult around here.", "rating": 3.5},
        ]
