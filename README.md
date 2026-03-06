# Nomad Ledger

A global finance tracker for digital nomads. Log expenses in any currency, track spending by category and country, and view converted totals — all from a clean dashboard.

**Stack:** Next.js 14 · FastAPI · PostgreSQL · Redis · Docker · JWT auth · Alembic migrations

---

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose v2
- Node.js 20+ (for local frontend dev)
- Python 3.12+ (for local backend dev)

---

## Quickstart

```bash
# 1. Clone and enter the repo
git clone <repo-url> nomad-ledger && cd nomad-ledger

# 2. Set up environment
cp .env.example .env
# Edit .env and set a strong SECRET_KEY

# 3. Build and start all services
docker compose up --build
```

Services:
| Service  | URL                    |
|----------|------------------------|
| Frontend | http://localhost:3000  |
| Backend  | http://localhost:8000  |
| API docs | http://localhost:8000/docs |

---

## Running Migrations

After the containers are up, run the initial schema migration:

```bash
docker compose exec backend alembic upgrade head
```

---

## Local Dev (without Docker)

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Set env vars (requires local postgres + redis)
export DATABASE_URL=postgresql+asyncpg://nomad:nomadpass@localhost:5432/nomadledger
export REDIS_URL=redis://localhost:6379
export SECRET_KEY=your-secret-key

# Run migrations
alembic upgrade head

# Start dev server
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
NEXT_PUBLIC_API_URL=http://localhost:8000 npm run dev
```

---

## API Reference

### Auth

| Method | Path           | Description                        | Auth |
|--------|----------------|------------------------------------|------|
| POST   | /auth/register | Register a new user                | No   |
| POST   | /auth/login    | Login, receive access+refresh JWT  | No   |
| POST   | /auth/refresh  | Exchange refresh token for new access token | No |

### Expenses

| Method | Path      | Description                        | Auth |
|--------|-----------|------------------------------------|------|
| GET    | /expenses | List authenticated user's expenses | Yes  |
| POST   | /expenses | Create a new expense               | Yes  |

**Register example:**
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"secret123","full_name":"Test User"}'
```

**Login example:**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"secret123"}'
```

**Create expense example:**
```bash
curl -X POST http://localhost:8000/expenses \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"amount":42.50,"currency":"EUR","category":"Food","date":"2026-03-06","country":"DE"}'
```

---

## Project Structure

```
nomad-ledger/
├── .env.example          # Environment variable template
├── docker-compose.yml    # All 4 services (postgres, redis, backend, frontend)
├── backend/
│   ├── alembic/          # Database migrations
│   ├── app/
│   │   ├── main.py       # FastAPI app + CORS
│   │   ├── config.py     # Settings via pydantic-settings
│   │   ├── database.py   # Async SQLAlchemy engine + session
│   │   ├── models/       # SQLAlchemy ORM models (User, Expense)
│   │   ├── schemas/      # Pydantic request/response schemas
│   │   ├── routers/      # Route handlers (auth, expenses)
│   │   └── services/     # Business logic (auth, currency conversion)
│   └── requirements.txt
└── frontend/
    └── src/
        ├── middleware.ts        # Route protection (JWT cookie check)
        ├── lib/api.ts           # API client helpers
        └── app/
            ├── (auth)/login/    # Login page
            └── (dashboard)/     # Protected dashboard layout + pages
```
