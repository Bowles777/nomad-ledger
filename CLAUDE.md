# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

### Docker (primary dev workflow)
```bash
docker compose up --build          # Start all services
docker compose up -d               # Start in background
docker compose down                # Stop all services
docker compose exec backend alembic upgrade head  # Run migrations
docker compose logs -f backend     # Tail backend logs
```

### Backend (local dev)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
alembic upgrade head               # Apply migrations
alembic revision --autogenerate -m "description"  # Create migration
```

### Frontend (local dev)
```bash
cd frontend
npm install
npm run dev     # Dev server on :3000
npm run build   # Production build
npm run lint    # ESLint
```

## Architecture

**Nomad Ledger** is a multi-currency expense tracker for digital nomads.

### Services (docker-compose.yml)
- `postgres:16-alpine` — Primary database (port 5432)
- `redis:7-alpine` — Rate cache (port 6379)
- `backend` — FastAPI on port 8000
- `frontend` — Next.js on port 3000

### Backend (`backend/app/`)
FastAPI with full async/await using SQLAlchemy 2.0 async mode + asyncpg.

- **`config.py`** — `Settings` via pydantic-settings, loaded from `.env`, cached via `@lru_cache`
- **`database.py`** — Async engine + `AsyncSessionLocal`; `get_db()` yields a session
- **`models/`** — SQLAlchemy ORM with UUID PKs and `Mapped[]` type hints
- **`schemas/`** — Pydantic v2 schemas for request/response validation
- **`routers/auth.py`** — `/auth/register`, `/auth/login`, `/auth/refresh`
- **`routers/expenses.py`** — `GET /expenses`, `POST /expenses` (requires Bearer token)
- **`services/auth.py`** — JWT creation/decode (access: 30 min, refresh: 7 days), `get_current_user` dependency
- **`services/currency.py`** — Frankfurter.app exchange rates with Redis cache (1h TTL)

**Alembic note**: `alembic/env.py` rewrites the async `postgresql+asyncpg://` URL to `postgresql+psycopg2://` for synchronous migrations. The `alembic.ini` `sqlalchemy.url` is intentionally left blank.

### Frontend (`frontend/src/`)
Next.js 14 App Router with TypeScript strict mode and Tailwind CSS.

- **`middleware.ts`** — Protects `/dashboard/*` via `access_token` cookie; redirects unauthenticated users to `/login`
- **`lib/api.ts`** — `apiFetch()` attaches Bearer token from localStorage; exports `login`, `logout`, `getExpenses`, `createExpense`
- **`app/(auth)/login/`** — Login form; on success stores token in both localStorage and cookie
- **`app/(dashboard)/`** — Protected dashboard layout with sidebar nav

### Auth flow
1. `POST /auth/login` returns `access_token` + `refresh_token` as JSON
2. Frontend stores both in `localStorage`, sets `access_token` cookie for middleware
3. All API calls send `Authorization: Bearer <access_token>`
4. Token refresh via `POST /auth/refresh` with the refresh token

### Environment variables (`.env.example` as template)
| Variable | Used by |
|---|---|
| `DATABASE_URL` | Backend (asyncpg URL) |
| `REDIS_URL` | Backend |
| `SECRET_KEY` | Backend (JWT signing) |
| `ALGORITHM` | Backend (HS256) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Backend |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Backend |
| `NEXT_PUBLIC_API_URL` | Frontend (API base URL) |
