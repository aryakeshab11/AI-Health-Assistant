# app/billing/webhooks.py
# Updated webhook skeleton with idempotent DB handling pattern.

import os
from typing import Any, Dict

import stripe
from fastapi import APIRouter, HTTPException, Request

router = APIRouter()

stripe.api_key = os.getenv('STRIPE_API_KEY')
endpoint_secret = os.getenv('STRIPE_WEBHOOK_SECRET')


def update_subscription_record(subscription_data: Dict[str, Any]):
    """Placeholder for idempotent local DB update.
    In production, check by stripe_subscription_id and update/create row.
    """
    # Example:
    # subscription_id = subscription_data.get('id')
    # customer_id = subscription_data.get('customer')
    # status = subscription_data.get('status')
    # upsert into subscriptions table where stripe_subscription_id = subscription_id
    print('subscription update', subscription_data.get('id'), subscription_data.get('status'))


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

    if event_type in ('customer.subscription.created', 'customer.subscription.updated', 'customer.subscription.deleted'):
        update_subscription_record(obj)
    elif event_type == 'invoice.payment_succeeded':
        print('invoice payment succeeded', obj.get('id'))
    elif event_type == 'invoice.payment_failed':
        print('invoice payment failed', obj.get('id'))

    return {'status': 'ok'}
