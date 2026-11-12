import pytest
from sqlalchemy.exc import SQLAlchemyError

from app.network_baseline import BaselineMonitor
from app.tx import TransactionError, managed_transaction


def test_baseline_monitor_flags_unexpected_path():
    monitor = BaselineMonitor()
    assert monitor.evaluate('10.0.0.1', 'GET', '/not-expected', 200) == 'unexpected_path'


def test_baseline_monitor_allows_normal_requests():
    monitor = BaselineMonitor()
    assert monitor.evaluate('10.0.0.1', 'GET', '/health', 200) is None


class FakeSession:
    def __init__(self):
        self.rollback_calls = 0
        self.commit_calls = 0
        self.closed = False

    def rollback(self):
        self.rollback_calls += 1

    def commit(self):
        self.commit_calls += 1

    def close(self):
        self.closed = True


def test_managed_transaction_rolls_back_on_error():
    session = FakeSession()
    with pytest.raises(TransactionError):
        with managed_transaction(session):
            raise SQLAlchemyError('db boom')

    assert session.rollback_calls == 1
    assert session.closed is True
