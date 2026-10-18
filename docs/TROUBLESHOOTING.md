# Troubleshooting Guide

If something goes wrong, follow these steps in order.

1) Service not starting
- Activate venv
- pip install -r requirements.txt
- Run: uvicorn app.main:app --reload
- Check logs for import errors and missing packages

2) OPEN_AI_KEY missing or invalid
- echo $OPEN_AI_KEY
- If missing, update .env and restart the server

3) Kaggle download failure
- Ensure ~/.kaggle/kaggle.json exists with correct username/key
- chmod 600 ~/.kaggle/kaggle.json
- Or set KAGGLE_USERNAME/KAGGLE_KEY env vars

4) FAISS index missing
- Run: python scripts/build_index.py --sample-rows 500
- Inspect data/faiss.index and data/doc_metadata.json

5) Payment / Stripe issues
- Ensure STRIPE_SECRET_KEY and STRIPE_WEBHOOK_SECRET are set in env
- Use Stripe CLI to forward webhooks locally during development

6) Running tests
- From backend: pytest -q
- If tests fail, run with -k to isolate failing tests

If none of the troubleshooting steps resolve the issue, open a new issue with details and include the outputs of the checked commands.
