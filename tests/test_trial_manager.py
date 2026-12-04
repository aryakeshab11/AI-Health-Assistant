# tests: basic unit tests for trial_manager logic using monkeypatch for stripe
# tests/test_trial_manager.py

import os
import pytest
from datetime import datetime, timezone, timedelta

from app.scheduler import trial_manager

class DummySub:
    def __init__(self, id, trial_end, customer, metadata=None):
        self.id = id
        self.trial_end = trial_end
        self.customer = customer
        self.metadata = metadata or {}

class DummyCustomer:
    def __init__(self, id, email):
        self.id = id
        self.email = email

class DummyPMList:
    def __init__(self, data):
        self.data = data

class DummyStripe:
    def __init__(self, subs, customers, pms):
        self._subs = subs
        self._customers = customers
        self._pms = pms

    def Subscription_list(self, status='trialing', limit=100):
        return self
    def auto_paging_iter(self):
        return iter(self._subs)

    def Customer_retrieve(self, cid):
        return self._customers.get(cid)

    def PaymentMethod_list(self, customer=None, type='card', limit=1):
        return DummyPMList(self._pms.get(customer, []))


@pytest.fixture
def monkey_stripe(monkeypatch):
    # Setup dummy stripe module mapping used by trial_manager
    return monkeypatch


def test_grace_and_downgrade(monkeypatch):
    # Create a subscription that ended 3 days ago and has no payment method
    past = int((datetime.now(timezone.utc) - timedelta(days=3)).timestamp())
    sub = DummySub('sub_1', past, 'cust_1', metadata={})
    cust = DummyCustomer('cust_1', 'test@example.com')

    # Patch stripe objects used in trial_manager
    class FakeStripe:
        api_key = 'sk_test'
        class Subscription:
            @staticmethod
            def list(status='trialing', limit=100):
                return type('X', (), {'auto_paging_iter': lambda: iter([sub])})()
            @staticmethod
            def delete(sid):
                return {'id': sid, 'deleted': True}
            @staticmethod
            def modify(sid, metadata=None):
                sub.metadata.update(metadata)
                return sub
        class Customer:
            @staticmethod
            def retrieve(cid):
                return cust
        class PaymentMethod:
            @staticmethod
            def list(customer=None, type='card', limit=1):
                return type('PM', (), {'data': []})()

    monkeypatch.setattr(trial_manager, 'stripe', FakeStripe)

    # Run the scheduler logic
    trial_manager.run_once()

    # After running, subscription should have metadata['grace_started_at'] set
    assert 'grace_started_at' in sub.metadata

