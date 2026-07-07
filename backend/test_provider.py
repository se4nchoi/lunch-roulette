#!/usr/bin/env python3
"""Quick unit test for the stub provider."""
import asyncio
import sys
import os

# Run from backend/ dir
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.providers.stub import StubProvider
from app.schemas.restaurant import SearchParams


async def main():
    p = StubProvider()

    # Test get_restaurant
    r = await p.get_restaurant("stub:1")
    assert r is not None, "get_restaurant returned None for stub:1"
    print(f"get_restaurant OK: {r.name}")

    # Test search_restaurants
    params = SearchParams(lat=37.5700, lng=127.0088, radius=5000)
    results = await p.search_restaurants(params)
    assert len(results) == 5, f"Expected 5 results, got {len(results)}"
    print(f"search_restaurants OK: {len(results)} restaurants")

    # Test cuisine filter
    params_cafe = SearchParams(lat=37.5700, lng=127.0088, radius=5000, cuisine="Cafe")
    results_cafe = await p.search_restaurants(params_cafe)
    assert len(results_cafe) == 1, f"Expected 1 cafe, got {len(results_cafe)}"
    print(f"cuisine filter OK: {results_cafe[0].name}")

    # Test open_now filter
    params_open = SearchParams(lat=37.5700, lng=127.0088, radius=5000, open_now=True)
    results_open = await p.search_restaurants(params_open)
    assert all(r.is_open for r in results_open), "open_now filter returned a closed restaurant"
    print(f"open_now filter OK: {len(results_open)} open restaurants")

    # Test reviews
    reviews = await p.get_reviews("stub:1")
    assert len(reviews) > 0
    print(f"get_reviews OK: {len(reviews)} reviews")

    print("\nAll provider tests passed ✓")


asyncio.run(main())
