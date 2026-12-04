# runbook: how to test the pricing and quota flow

1) Create Stripe test price.
   export STRIPE_API_KEY=sk_test_xxx
   ./scripts/create_stripe_price.sh

2) Export env vars.
   export DATABASE_URL=... 
   export REDIS_URL=redis://localhost:6379/0
   export STRIPE_API_KEY=sk_test_xxx
   export STRIPE_WEBHOOK_SECRET=whsec_xxx

3) Run Redis locally.
   docker run -d --name redis -p 6379:6379 redis:7

4) Run migrations.
   alembic upgrade head

5) Start app.
   uvicorn app.main:app --reload

6) Test free quota exhaustion.
   - sign in as a test user without a paid plan
   - trigger enough usage to exceed free quota
   - expect HTTP 402 with upgrade prompt

7) Test webhook flow.
   - create a Stripe test checkout or subscription
   - send webhook to your local app via Stripe CLI or public tunnel
   - confirm row in subscriptions table updates and admin metrics change

8) Review admin dashboard.
   - open /admin/metrics or dashboard.html
   - verify active subscriptions, total tokens, estimated cost.
