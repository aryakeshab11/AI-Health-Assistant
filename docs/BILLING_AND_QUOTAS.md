# Billing, quotas, and analytics setup

This document explains how to enable the new billing, quota, and usage-tracking features added to the chore/docs-ci-setup branch.

Environment variables (add to your deployment environment or CI secrets):
- DATABASE_URL: SQLAlchemy DB URL for the app
- STRIPE_API_KEY: Stripe secret key (test key for testing)
- STRIPE_WEBHOOK_SECRET: Stripe webhook signing secret (recommended for production)
- STRIPE_PRICE_ID: (Optional) price id created for $3.99 semiannual; script can create if missing

Scripts & files added
- scripts/create_stripe_price.sh  — create product & recurring price ($3.99 every 6 months) in Stripe
- alembic/versions/0002_add_subscriptions.py — migration to add subscriptions table
- alembic/versions/0003_create_usage_events.py — migration to add usage_events table
- app/billing/webhooks.py — Stripe webhook handlers skeleton
- app/analytics/usage_collector.py — helper to record usage events (tokens & cost)
- app/middleware/quota.py — lightweight quota enforcement (demo; use Redis in production)
- app/api/admin/metrics.py — basic admin metrics endpoint

How to run (basic)
1) Create the Stripe product and price (test mode):
   export STRIPE_API_KEY=sk_test_xxx
   ./scripts/create_stripe_price.sh
   # Note the printed PRICE_ID and set STRIPE_PRICE_ID in env for Checkout flows

2) Apply alembic migrations:
   export DATABASE_URL="postgresql+psycopg2://user:pass@host:5432/dbname"
   alembic upgrade head

3) Configure and run the app with the STRIPE_WEBHOOK_SECRET set and mount the webhook endpoint behind HTTPS (Stripe requires publicly reachable webhook or use stripe CLI forwarder in dev).

4) Enable quota enforcement in your LLM call paths by invoking quota_dependency(user_id=...) or check_and_consume_quota before calling the model. On quota exceed, return a 402 status and instruct user to upgrade.

Notes & next steps
- The quota middleware currently uses an in-memory store for demo purposes. For production stability across multiple instances, use Redis with INCR and EXPIRE semantics.
- The usage collector records events into the DB and can be expanded to estimate per-token cost by model. You should define cost-per-token rates for your selected models to compute estimated cost.
- The webhook handler is a skeleton; wire it into your FastAPI/Flask app and implement idempotent DB updates for subscription events.

If you want, I can now:
- Add Redis-based quota implementation and tests
- Wire the webhook handler into the app router and add unit tests
- Add a small admin dashboard UI (React) to view MRR/ARR and LLM spend

Reply with which of these additional tasks you want next.