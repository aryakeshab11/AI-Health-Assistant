# User Support

This document helps users self-serve and troubleshoot common issues.

Getting started
- Ensure you have configured OPEN_AI_KEY and (if you plan to index) Kaggle credentials.
- Start the server: uvicorn app.main:app --reload --port 8000
- Use /health to verify the service is running.

Common issues
- Missing OPEN_AI_KEY: the API will return an error mentioning the env var. Export it or add to .env.
- Kaggle download errors: ensure ~/.kaggle/kaggle.json exists and has permission 600 or set KAGGLE_USERNAME/KAGGLE_KEY env vars.
- FAISS errors: confirm faiss-cpu is installed and the index file exists at data/faiss.index.

Trial & Payments
- Start a free 7-day trial via POST /payments/trial (authenticated).
- After trial expiration, purchase a $1 lifetime license via /payments/checkout.
- No refunds after purchase (see PRIVACY.md and DISCLAIMER.md).

Opening issues
- Use the templates (bug/feature/question). Include logs, env, and steps you performed.

Support escalation
- If your issue is urgent and not resolved via docs, open an issue and tag it `triage` and `security` when relevant.
