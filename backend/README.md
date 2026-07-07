# Lunch Roulette — Backend

FastAPI application serving the restaurant search and recommendation API.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys (optional for Phase 1 — stub provider works without keys)
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/restaurants/search` | Search nearby restaurants |
| GET | `/api/restaurants/{id}` | Get restaurant details |

### Search Parameters

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `lat` | float | required | User latitude |
| `lng` | float | required | User longitude |
| `radius` | int | 500 | Radius in metres (100–5000) |
| `cuisine` | string | — | Cuisine filter |
| `price_tier` | int | — | 1/2/3 |
| `open_now` | bool | false | Only open restaurants |
| `min_rating` | float | — | Minimum rating 0–5 |

## Provider System

Set `RESTAURANT_PROVIDER` in `.env`:

- `stub` — hardcoded seed data (default, no keys needed)
- `naver` — Naver Local Search API (Phase 4)
- `kakao` — Kakao Local API (Phase 4)

## Project Layout

```
app/
├── main.py          # FastAPI app + CORS + lifespan
├── api/
│   └── routes/
│       ├── health.py
│       └── restaurants.py
├── core/
│   ├── config.py    # pydantic-settings
│   └── database.py  # SQLAlchemy async
├── models/
│   └── restaurant.py
├── schemas/
│   └── restaurant.py
└── providers/
    ├── base.py      # Protocol interface
    ├── stub.py      # Stub implementation
    └── registry.py  # Provider factory
```
