# 🍱 Lunch Roulette

> Spin the wheel, find your lunch. A fast, trustworthy restaurant recommender for when you can't decide.

## Stack

| Layer | Tech |
|-------|------|
| Frontend | Next.js 14 (App Router), TypeScript, Tailwind CSS, shadcn/ui |
| Backend | FastAPI, Python 3.12, SQLAlchemy, SQLite |
| Map display | Leaflet + OpenStreetMap |
| Data providers | Naver Local API, Kakao Local API (Phase 4) |
| AI (optional) | OpenAI-compatible chat completions (Phase 6) |

## Quick Start (WSL / Linux)

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
# → http://localhost:8000
```

### Frontend

```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
# → http://localhost:3000
```

## Project Structure

```
lunch-roulette/
├── frontend/     # Next.js app
├── backend/      # FastAPI app
│   └── app/
│       ├── api/       # Route handlers
│       ├── core/      # Config, DB session
│       ├── models/    # SQLAlchemy ORM
│       ├── schemas/   # Pydantic I/O schemas
│       └── providers/ # Provider interface (Phase 4)
└── README.md
```

## Development Phases

- [x] **Phase 1** — Project structure, dependencies, skeletons
- [ ] **Phase 2** — Frontend UI (cards, filters, roulette)
- [ ] **Phase 3** — Backend APIs
- [ ] **Phase 4** — Provider layer (Naver / Kakao)
- [ ] **Phase 5** — Recommendation engine
- [ ] **Phase 6** — AI review summaries
- [ ] **Phase 7** — Polish, caching, deployment

## Environment Variables

See `backend/.env.example` and `frontend/.env.local.example` for all required keys.
