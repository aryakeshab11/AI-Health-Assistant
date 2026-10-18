from __future__ import annotations

import os
import hashlib
from datetime import datetime, timedelta
from typing import Optional

from fastapi import APIRouter, HTTPException, Request

router = APIRouter(prefix="/payments", tags=["payments"]) 

STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")

try:
    import stripe
    stripe.api_key = STRIPE_SECRET_KEY
except Exception:
    stripe = None


# Simple license model helper (replace with real DB model integration)
LICENSES_DIR = "data/licenses"
os.makedirs(LICENSES_DIR, exist_ok=True)


def _write_license_record(record: dict):
    import json, uuid
    key = uuid.uuid4().hex
    record_path = os.path.join(LICENSES_DIR, f"{key}.json")
    with open(record_path, "w", encoding="utf-8") as fh:
        json.dump(record, fh)
    return key


@router.post("/checkout")
async def create_checkout(request: Request):
    if stripe is None:
        raise HTTPException(status_code=503, detail="Stripe library not configured on server.")
    body = await request.json()
    country = body.get("country") or "US"
    # canonical USD price: 1 USD
    price_usd_cents = 100
    # create checkout session
    try:
        # Use Stripe Checkout
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{"price_data": {"currency": "usd", "product_data": {"name": "AI-Health-Coach Lifetime"}, "unit_amount": price_usd_cents}, "quantity": 1}],
            mode="payment",
            success_url=body.get("success_url") or "https://example.com/success?session_id={CHECKOUT_SESSION_ID}",
            cancel_url=body.get("cancel_url") or "https://example.com/cancel",
        )
        return {"checkout_url": session.url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    if stripe is None:
        raise HTTPException(status_code=503, detail="Stripe library not configured on server.")
    payload = await request.body()
    sig = request.headers.get("stripe-signature")
    try:
        event = stripe.Webhook.construct_event(payload, sig, STRIPE_WEBHOOK_SECRET)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Webhook error: {e}")

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        # create a license record
        record = {
            "provider": "stripe",
            "amount_usd": session.get("amount_total") / 100.0 if session.get("amount_total") else 1.0,
            "currency": session.get("currency") or "usd",
            "created_at": datetime.utcnow().isoformat(),
            "session_id": session.get("id"),
        }
        key = _write_license_record(record)
        # in a real app, attach license to user account
    return {"status": "ok"}


@router.post("/trial")
async def start_trial(request: Request):
    body = await request.json()
    user_id = body.get("user_id") or "anonymous"
    record = {
        "provider": "trial",
        "user_id": user_id,
        "amount_usd": 0.0,
        "currency": "USD",
        "created_at": datetime.utcnow().isoformat(),
        "trial_expires_at": (datetime.utcnow() + timedelta(days=7)).isoformat(),
        "active": True,
    }
    key = _write_license_record(record)
    return {"license_key": key, "trial_expires_at": record["trial_expires_at"]}
