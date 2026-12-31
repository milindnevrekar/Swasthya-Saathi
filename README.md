# Swasthya Saathi

Full-stack foundation for a multilingual public-health scheme information and document-readiness assistant.

## Non-negotiable content safety
- No scheme facts, eligibility rules, benefits, deadlines, or document requirements are included in this starter.
- Add scheme content only from the organiser-approved information pack.
- Every answer must retain source/version provenance.
- If approved evidence is missing or ambiguous, return `not_available`; never guess.
- The app is informational and does not make official eligibility or application decisions.

## Stack
- React + TypeScript + Vite
- Python + FastAPI + SQLAlchemy 2 + Alembic
- PostgreSQL
- Argon2id password hashing; JWT in HttpOnly cookies
- API rate limiting, role checks, ownership checks, pagination
- Pytest backend tests

## Quick start (Docker)
1. Copy `.env.example` to `.env` and replace `SECRET_KEY` with a long random value.
2. Run `docker compose up --build`.
3. Frontend: http://localhost:5173
4. API docs: http://localhost:8000/docs
5. Health: http://localhost:8000/health

## Local development without Docker

### Backend
```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example ../.env
alembic upgrade head
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Test
```bash
cd backend
pytest -q
```

## Migration workflow
```bash
cd backend
alembic revision --autogenerate -m "describe change"
alembic upgrade head
```

## Current implementation boundaries
Implemented in this starter: app shell, health endpoint, DB models, registration/login/logout foundation, Argon2id, HttpOnly cookie configuration, role dependency, ownership helper, pagination helper, rate limiting, migration scaffold, and tests.
Not implemented: approved scheme dataset, RAG ingestion/retrieval, real document checklist rules, speech-provider integrations, production deployment, encrypted backup automation, email verification, password reset, and security review.

## Security operations
- Never commit `.env`, credentials, tokens, or database dumps.
- Set a unique `SECRET_KEY` in every environment.
- Use HTTPS in production; cookies are Secure by default outside development.
- Use managed PostgreSQL encryption at rest plus encrypted off-site backups. Verify restore drills.
- Configure trusted origins, proxy headers, logging, monitoring, retention and incident response before deployment.
