---
This draft PR continues work to harden the repository, add CI/security checks, and scaffold production-ready operations.

Primary changes in this branch (high level):
- Documentation: README, PRIVACY, DISCLAIMER, USER_SUPPORT, TROUBLESHOOTING
- CI & security: GitHub Actions with linting, type checks, pip-audit, bandit, gitleaks, and a daily quickchecks workflow
- Payments & licensing: Stripe Checkout scaffolding, trial endpoint, and a DB-backed License model
- Retrieval & QA: FAISS index builder updated to produce structured metadata with SHA256 provenance and QA endpoint now returns structured sources
- Security lab & testing: honeypot docs & docker-compose, DNS sinkhole guide, IR runbook, Rules of Engagement template, Atomic Red Team wrapper (dry-run only), and hardening docs
- Dockerization: Dockerfile and docker-compose for local dev
- Database migrations: Alembic configured with an initial migration to create the licenses table

What I added in this update (important files):
- Alembic migration and config (alembic/env.py, alembic/versions/0001_create_licenses.py, alembic.ini)
- .env.example and production hardening docs
- Honeypot and security test orchestration artifacts

Reviewer checklist (please validate):
- [ ] Secrets are added to GitHub / deployment environment (OPEN_AI_KEY, STRIPE_* keys, KAGGLE creds, DB URL)
- [ ] CI checks pass (ruff, mypy, pytest, pip-audit, bandit)
- [ ] Docker Compose can start the stack locally and health endpoint returns 200
- [ ] Alembic migrations run successfully (alembic upgrade head)
- [ ] Stripe test-mode checkout & webhook flow tested with Stripe CLI
- [ ] Security testing conducted only in isolated lab and with signed ROE

Notes / next steps I will take after this PR:
- Create follow-up issues for: Razorpay/eSewa/Khalti integrations, Docker image hardening, monitoring/Sentry integration, frontend checkout UI, trial email reminders
- Help triage any CI failures and supply fixes

Tagging repository collaborators for review: request reviewers via the PR UI (select "Repository collaborators").

---
