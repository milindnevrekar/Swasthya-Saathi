# Security baseline

## Implemented in source
- Password hashing uses Argon2id via `pwdlib`.
- JWT is stored in an HttpOnly cookie, not localStorage.
- Cookie Secure is configurable and should be true behind HTTPS in production.
- SameSite=Lax and credentialed CORS restricted to configured frontend origin.
- SQLAlchemy ORM parameterizes values; do not build SQL by string concatenation.
- Role dependency and resource ownership helper are provided.
- API rate limiting and bounded pagination helper are provided.
- Secrets are read from environment settings and `.env` is ignored.

## Still required before production
- Replace development secret; secret rotation and managed secret storage.
- Enforce HTTPS, trusted proxy configuration, CSRF strategy for cookie-authenticated state changes, and exact production CORS origins.
- Add account lockout/abuse detection, email verification, password reset, session revocation and audit events.
- Add comprehensive RBAC policy tests and ownership tests for every resource route.
- Add endpoint-specific rate limits and distributed limiter storage for multiple workers.
- Add encrypted backups, key management, restore tests and documented retention.
- Add dependency scanning, SAST, DAST, threat modelling and independent review.

## Backup policy
Use PostgreSQL backups encrypted before leaving the trusted environment, store keys separately in a managed KMS, restrict restore access, define retention, and conduct restore drills. No backup automation is included in this starter.
