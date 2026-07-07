from fastapi import APIRouter, Depends, HTTPException, Query

from app.providers.base import RestaurantProvider
from app.providers.registry import get_provider
from app.schemas.restaurant import RestaurantDetail, RestaurantSummary, SearchParams, SearchResponse

router = APIRouter(prefix="/restaurants", tags=["restaurants"])


def provider_dep() -> RestaurantProvider:
    """FastAPI dependency that injects the active provider."""
    return get_provider()


@router.get("/search", response_model=SearchResponse)
async def search_restaurants(
    lat: float = Query(..., description="User latitude"),
    lng: float = Query(..., description="User longitude"),
    radius: int = Query(500, description="Search radius in metres", ge=100, le=5000),
    cuisine: str | None = Query(None, description="Cuisine filter"),
    price_tier: int | None = Query(None, description="1=$  2=$$  3=$$$", ge=1, le=3),
    open_now: bool = Query(False, description="Only show currently open restaurants"),
    min_rating: float | None = Query(None, description="Minimum rating", ge=0, le=5),
    provider: RestaurantProvider = Depends(provider_dep),
) -> SearchResponse:
    params = SearchParams(
        lat=lat,
        lng=lng,
        radius=radius,
        cuisine=cuisine,
        price_tier=price_tier,
        open_now=open_now,
        min_rating=min_rating,
    )
    restaurants = await provider.search_restaurants(params)
    return SearchResponse(
        restaurants=restaurants,
        total=len(restaurants),
        provider=type(provider).__name__,
    )


@router.get("/{restaurant_id}", response_model=RestaurantDetail)
async def get_restaurant(
    restaurant_id: str,
    provider: RestaurantProvider = Depends(provider_dep),
) -> RestaurantDetail:
    restaurant = await provider.get_restaurant(restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail=f"Restaurant '{restaurant_id}' not found")
    return restaurant
