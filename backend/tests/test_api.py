import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.exc import SQLAlchemyError

import app.main as main_module
from app.network_baseline import BaselineMonitor
from app.tx import TransactionError, managed_transaction


@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.headers["x-security-baseline-status"] == "normal"


@pytest.mark.asyncio
async def test_chat_requires_auth(monkeypatch):
    monkeypatch.setenv("AUTH_DISABLED", "false")
    monkeypatch.delenv("AUTH_ISSUER", raising=False)
    monkeypatch.delenv("AUTH_AUDIENCE", raising=False)
    monkeypatch.delenv("AUTH_PUBLIC_KEY", raising=False)
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.post("/chat", json={"message": "hello"})
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_qa_requires_auth(monkeypatch):
    monkeypatch.setenv("AUTH_DISABLED", "false")
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.post("/qa", json={"query": "wellness"})
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_chat_with_explicit_local_dev_auth(monkeypatch):
    monkeypatch.setenv("AUTH_DISABLED", "true")
    monkeypatch.setattr(main_module, "call_llm", lambda message, goals=None, context=None, model=None: "fake-reply")
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.post("/chat", json={"message": "hello coach"})
    assert response.status_code == 200
    assert response.json()["reply"] == "fake-reply"


def test_baseline_monitor_flags_unexpected_path_without_becoming_authz():
    monitor = BaselineMonitor()
    assert monitor.evaluate("10.0.0.1", "GET", "/not-expected", 404) == "unexpected_path"


def test_baseline_monitor_allows_expected_path_and_payment_prefix():
    monitor = BaselineMonitor()
    assert monitor.evaluate("10.0.0.1", "GET", "/health", 200) is None
    assert monitor.evaluate("10.0.0.2", "POST", "/payments/trial", 200) is None


def test_baseline_monitor_flags_rate_and_server_error_spikes():
    rate_monitor = BaselineMonitor({"max_requests_per_minute": 1})
    assert rate_monitor.evaluate("10.0.0.1", "GET", "/health", 200) is None
    assert rate_monitor.evaluate("10.0.0.1", "GET", "/health", 200) == "rate_limit_exceeded"

    error_monitor = BaselineMonitor({"max_failed_requests_per_minute": 1})
    assert error_monitor.evaluate("10.0.0.1", "GET", "/health", 500) is None
    assert error_monitor.evaluate("10.0.0.1", "GET", "/health", 500) == "error_spike"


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


def test_managed_transaction_commits_and_closes_on_success():
    session = FakeSession()
    with managed_transaction(session):
        pass
    assert session.commit_calls == 1
    assert session.rollback_calls == 0
    assert session.closed


def test_managed_transaction_rolls_back_sqlalchemy_error():
    session = FakeSession()
    with pytest.raises(TransactionError):
        with managed_transaction(session):
            raise SQLAlchemyError("db boom")
    assert session.rollback_calls == 1
    assert session.commit_calls == 0
    assert session.closed


def test_managed_transaction_rolls_back_application_error():
    session = FakeSession()
    with pytest.raises(ValueError):
        with managed_transaction(session):
            raise ValueError("processing failure")
    assert session.rollback_calls == 1
    assert session.commit_calls == 0
    assert session.closed
