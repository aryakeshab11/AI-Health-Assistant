# Stripe webhook skeleton: handle subscription lifecycle events
# app/billing/webhooks.py

import os
import stripe
from fastapi import APIRouter, Request, HTTPException

router = APIRouter()
stripe.api_key = os.getenv('STRIPE_API_KEY')
endpoint_secret = os.getenv('STRIPE_WEBHOOK_SECRET')

@router.post('/webhooks/stripe')
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature')

    if endpoint_secret:
        try:
            event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f'Webhook signature verification failed: {e}')
    else:
        # If no endpoint secret configured (dev only), parse directly
        try:
            event = stripe.Event.construct_from(request.json(), stripe.api_key)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f'Failed to parse event: {e}')

    # Handle relevant events
    typ = event['type']
    data = event['data']['object']

    if typ == 'invoice.payment_succeeded':
        # mark subscription active, record revenue event
        # TODO: idempotent DB updates
        print('invoice.payment_succeeded', data.get('id'))

    elif typ == 'invoice.payment_failed':
        print('invoice.payment_failed', data.get('id'))
        # trigger dunning actions, notify user

    elif typ == 'customer.subscription.deleted' or typ == 'customer.subscription.updated':
        print('subscription event', typ)
        # update subscription status in DB

    # Add other handlers as needed

    return {'status': 'ok'}
