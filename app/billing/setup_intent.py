# Stripe SetupIntent endpoint (FastAPI router)
# app/billing/setup_intent.py

import os

import stripe
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
stripe.api_key = os.getenv('STRIPE_API_KEY')
STRIPE_PRICE_ID = os.getenv('STRIPE_PRICE_ID')

class SetupIntentRequest(BaseModel):
    user_id: str
    email: str

@router.post('/billing/create-setup-intent')
async def create_setup_intent(req: SetupIntentRequest):
    if not stripe.api_key:
        raise HTTPException(status_code=500, detail='Stripe not configured')

    # Create or retrieve a Stripe customer for this user
    # In production, store stripe_customer_id on the user row and reuse
    try:
        # Create a customer with metadata to tie back to user_id
        customer = stripe.Customer.create(email=req.email, metadata={'user_id': req.user_id})

        # Create a SetupIntent for the customer so they can attach a payment method
        si = stripe.SetupIntent.create(customer=customer.id)

        return {
            'client_secret': si.client_secret,
            'stripe_customer_id': customer.id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Stripe error: {e}')
