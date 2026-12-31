# Six-week roadmap and evidence gates

| Week | Deliverable | Evidence required |
|---|---|---|
| 1 | Full-stack foundation | Local boot, health response, DB migration, auth tests, frontend build |
| 2 | Approved knowledge pipeline | Organiser-approved source pack, source registry, ingestion tests, provenance |
| 3 | Scheme discovery | Search and grounded answers with citations; abstention tests |
| 4 | Document readiness | Source-backed checklists and missing-information workflow |
| 5 | Eight languages and speech | Reviewed translations, language tests, speech adapters |
| 6 | Hardening and demo | Security review, accessibility, restore drill, deployment rehearsal |

## Week 1 checklist
- [x] Repository documentation and initial structure
- [x] React + TypeScript starter
- [x] FastAPI service and `/health`
- [x] SQLAlchemy models and Alembic migration scaffold
- [x] Argon2id password hashing foundation
- [x] HttpOnly cookie authentication foundation
- [x] Role and ownership dependency foundations
- [x] Rate limiting and pagination helpers
- [x] Backend tests authored
- [ ] Install dependencies and run tests locally
- [ ] Run DB migration against PostgreSQL
- [ ] Verify frontend build and API integration

A checked item means source code is included; it does not mean runtime verification passed.
