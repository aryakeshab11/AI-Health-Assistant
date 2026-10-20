# AI-Health-Coach

AI-Health-Coach is a FastAPI-based backend providing authentication, a retrieval-augmented QA pipeline over public NHANES dataset, and an LLM wrapper backed by OpenAI.

This branch adds documentation, CI, security checks, payments scaffolding, and improved retrieval provenance.

Quick links
- API: backend/app/main.py
- QA router: backend/app/qa.py
- Indexing scripts: scripts/fetch_nhanes.py, scripts/build_index.py
- Payments scaffolding: backend/app/payments.py

Prerequisites
- Python 3.11+
- Git
- An OpenAI API key (set OPEN_AI_KEY)
- Kaggle credentials (kaggle.json in ~/.kaggle or KAGGLE_USERNAME/KAGGLE_KEY env vars)
- Stripe account for payments (STRIPE_SECRET_KEY + STRIPE_WEBHOOK_SECRET) — see PAYMENT.md

Quick start (development)

1. Clone and switch branch

   git clone git@github.com:aryakeshab11/AI-Health-Coach.git
   cd AI-Health-Coach
   git fetch origin
   git switch chore/docs-ci-setup

2. Create venv & install

   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

3. Configure environment

Create a .env (do NOT commit) with at least:

LLM_MODEL=gpt-4o-mini
OPEN_AI_KEY=sk-...
DATABASE_URL=sqlite:///./backend/dev.db
SECRET_KEY=replace-with-long-secret
KAGGLE_USERNAME=your_kaggle_username
KAGGLE_KEY=your_kaggle_key
STRIPE_SECRET_KEY=sk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...

4. Initialize DB & run

python -c "from app.database import init_db; init_db()"
uvicorn app.main:app --reload --port 8000

5. Build a quick sample index (fast, low-cost)

python scripts/fetch_nhanes.py
python scripts/build_index.py --sample-rows 500

6. Try the QA endpoint

POST http://localhost:8000/qa
Body: {"query":"What kind of health data is in this dataset?","k":5}

Security & secrets
- Never commit API keys or kaggle.json.
- The repository includes GitHub Actions that scan for secrets (gitleaks) and enforce commit signing on PRs.

Paid access & trial
- The application supports a $1 lifetime license (localized display). A free 7-day trial is available; after the trial the user must explicitly purchase the license. All sales are final—no refunds.

Support & troubleshooting
- See docs/USER_SUPPORT.md and docs/TROUBLESHOOTING.md for common problems and fixes.

Contributing
- See CONTRIBUTING.md for reporting issues and PR guidelines. This repository requires signed commits for PRs.
