# Webhook enhancements: trial_will_end handling, invoice events, and dunning
# app/billing/webhooks.py (merge/replace with earlier skeleton)

import os
from typing import Any, Dict

import stripe
from fastapi import APIRouter, HTTPException, Request

router = APIRouter()

stripe.api_key = os.getenv('STRIPE_API_KEY')
endpoint_secret = os.getenv('STRIPE_WEBHOOK_SECRET')


def send_email(to_email: str, subject: str, body: str):
    print(f"EMAIL to={to_email} subject={subject}\n{body}\n")


def update_subscription_record(subscription_data: Dict[str, Any]):
    # Upsert local subscription by stripe_subscription_id
    # Minimal implementation: update status and next_billing_at if available
    stripe_sub_id = subscription_data.get('id')
    status = subscription_data.get('status')
    current_period_end = subscription_data.get('current_period_end')

    # Example local DB update
    from sqlalchemy import create_engine, text
    DATABASE_URL = os.getenv('DATABASE_URL')
    if not DATABASE_URL:
        return
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        conn.execute(
            text("UPDATE subscriptions SET status = :status, next_billing_at = to_timestamp(:nperiod) WHERE stripe_subscription_id = :sid"),
            {'status': status, 'nperiod': int(current_period_end or 0), 'sid': stripe_sub_id}
        )


@router.post('/webhooks/stripe')
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig = request.headers.get('stripe-signature')

    if not endpoint_secret:
        raise HTTPException(status_code=400, detail='STRIPE_WEBHOOK_SECRET not configured')

    try:
        event = stripe.Webhook.construct_event(payload, sig, endpoint_secret)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f'Webhook verification failed: {exc}')

    event_type = event.get('type')
    obj = event.get('data', {}).get('object', {})

    # Handle trial will end: send reminders
    if event_type == 'customer.subscription.trial_will_end':
        sub = obj
        cust_id = sub.get('customer')
        try:
            cust = stripe.Customer.retrieve(cust_id)
            email = cust.email or sub.get('metadata', {}).get('user_email') or 'user@unknown'
            # Send reminder email
            send_email(
                email,
                'Your trial is ending soon',
                f"Your 7-day trial will end soon. Add a card to keep Pro features."
            )
        except Exception:
            pass

    elif event_type == 'invoice.payment_succeeded':
        # Mark subscription active and send welcome email
        invoice = obj
        sub_id = invoice.get('subscription')
        cust_id = invoice.get('customer')
        try:
            cust = stripe.Customer.retrieve(cust_id)
            email = cust.email or 'user@unknown'
            send_email(email, 'Payment received — welcome to Pro', 'Thanks for subscribing!')
            # Update local subscription record
            sub = stripe.Subscription.retrieve(sub_id)
            update_subscription_record(sub)
        except Exception:
            pass

    elif event_type == 'invoice.payment_failed':
        invoice = obj
        cust_id = invoice.get('customer')
        sub_id = invoice.get('subscription')
        try:
            cust = stripe.Customer.retrieve(cust_id)
            email = cust.email or 'user@unknown'
            send_email(email, 'Payment failed', 'Your recent payment failed. Please update your card to avoid losing Pro access.')
        except Exception:
            pass

    elif event_type in ('customer.subscription.created', 'customer.subscription.updated', 'customer.subscription.deleted'):
        update_subscription_record(obj)

    # Other events can be added here

    return {'status': 'ok'}
