# Scheduler for trial management (runs as a cron job or periodic worker)
# app/scheduler/trial_manager.py

import os
import time
from datetime import datetime, timezone

import stripe
from sqlalchemy import create_engine, text

stripe.api_key = os.getenv('STRIPE_API_KEY')
DATABASE_URL = os.getenv('DATABASE_URL')

# Grace window in seconds (48 hours)
GRACE_WINDOW_SECONDS = 48 * 3600

_engine = create_engine(DATABASE_URL) if DATABASE_URL else None


def send_email(to_email: str, subject: str, body: str):
    # Minimal placeholder. Integrate with your email provider.
    print(f"EMAIL to={to_email} subject={subject}\n{body}\n")


def mark_local_subscription_as_downgraded(stripe_sub_id: str):
    if _engine is None:
        print('No DATABASE_URL; skipping local DB update')
        return
    with _engine.connect() as conn:
        # Try to set subscriptions.status = 'canceled' and link to license/user downgrade
        conn.execute(
            text("UPDATE subscriptions SET status='canceled', updated_at=now() WHERE stripe_subscription_id = :sid"),
            {'sid': stripe_sub_id}
        )
        # Optionally, find license/user and set plan to 'free' — depends on your schema
        # Example: UPDATE licenses SET plan='free' WHERE user_id = (SELECT user_id FROM subscriptions WHERE stripe_subscription_id = :sid)


def run_once():
    if not stripe.api_key:
        print('STRIPE_API_KEY not configured')
        return

    print('Checking Stripe subscriptions in trialing status...')
    # List subscriptions currently in 'trialing'
    subs = stripe.Subscription.list(status='trialing', limit=100)

    now_ts = int(datetime.now(timezone.utc).timestamp())

    for s in subs.auto_paging_iter():
        sub_id = s.id
        trial_end = s.trial_end
        customer_id = s.customer
        metadata = s.metadata or {}

        # Ensure we have trial_end
        if not trial_end:
            continue

        # If trial not yet ended, optionally ensure reminders will be sent by webhook (trial_will_end hook)
        if trial_end > now_ts:
            continue

        # trial has ended
        # Check if customer has a payment method attached
        try:
            cust = stripe.Customer.retrieve(customer_id)
        except Exception as e:
            print('Failed to retrieve customer', customer_id, e)
            continue

        # Determine if any card payment method exists for the customer
        pm_list = stripe.PaymentMethod.list(customer=customer_id, type='card', limit=1)
        has_payment_method = len(pm_list.data) > 0

        grace_started_at = metadata.get('grace_started_at')

        if not has_payment_method and not grace_started_at:
            # Start grace window: set metadata on Stripe subscription and notify user
            now_iso = datetime.now(timezone.utc).isoformat()
            try:
                stripe.Subscription.modify(sub_id, metadata={'grace_started_at': now_iso})
                # send email to customer to add card
                email = cust.email or metadata.get('user_email') or 'user@unknown'
                send_email(
                    email,
                    'Your trial ended — add a card to keep Pro',
                    f"Your 7-day trial ended. You have 48 hours (until {now_iso} + 48h) to add a card to keep Pro.\nPlease visit your account to add a payment method."
                )
                print(f'Started grace window for subscription {sub_id}')
            except Exception as e:
                print('Failed to set grace_started_at metadata', e)
            continue

        if not has_payment_method and grace_started_at:
            # Parse grace_started_at and check if > 48 hours elapsed
            try:
                gs_dt = datetime.fromisoformat(grace_started_at)
            except Exception:
                # if parsing fails, enforce downgrade immediately
                gs_dt = datetime.now(timezone.utc)

            elapsed = (datetime.now(timezone.utc) - gs_dt).total_seconds()
            if elapsed >= GRACE_WINDOW_SECONDS:
                # Downgrade: cancel Stripe subscription and mark local DB
                try:
                    stripe.Subscription.delete(sub_id)
                except Exception as e:
                    print('Warning: failed to cancel subscription on Stripe', e)

                mark_local_subscription_as_downgraded(sub_id)
                # Notify user
                email = cust.email or metadata.get('user_email') or 'user@unknown'
                send_email(
                    email,
                    'Your trial has ended and account downgraded',
                    'Your trial ended and no payment method was added within the 48-hour grace period. Your account has been downgraded to the Free plan.'
                )
                print(f'Downgraded subscription {sub_id} due to missing payment method')
            else:
                print(f'Grace still active for {sub_id} (elapsed {elapsed}s)')
            continue

        # If has payment method, do nothing here — Stripe will attempt billing
        print(f'Subscription {sub_id} has payment method attached; no action required')


if __name__ == '__main__':
    run_once()
