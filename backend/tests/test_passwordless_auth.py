import pytest
from fastapi import HTTPException
from httpx import ASGITransport, AsyncClient

import app.auth_routes as auth_routes
from app.db import Base, engine
from app.main import app
from app.models import EmailLoginCode, User


@pytest.fixture(autouse=True)
def reset_auth_tables():
    Base.metadata.create_all(bind=engine)
    db = next(__import__("app.db", fromlist=["get_db"]).get_db())
    db.query(EmailLoginCode).delete()
    db.query(User).delete()
    db.commit()
    db.close()
    yield


@pytest.fixture(autouse=True)
def auth_environment(monkeypatch):
    monkeypatch.setenv("AUTH_SECRET_KEY", "test-secret-key-with-at-least-32-characters")
    monkeypatch.setenv("AUTH_DISABLED", "false")


@pytest.mark.asyncio
async def test_auth_request_and_verify_creates_user_and_single_use_token(monkeypatch):
    monkeypatch.setattr(auth_routes, "_send_code", lambda email, code: setattr(auth_routes, "_send_code_for_test", code))
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        requested = await client.post("/auth/request-code", json={"email": "Person@example.com"})
        assert requested.status_code == 202
        code = auth_routes._send_code_for_test
        verified = await client.post("/auth/verify-code", json={"email": "person@example.com", "code": code})
        assert verified.status_code == 200
        assert verified.json()["token_type"] == "bearer"
        duplicate = await client.post("/auth/verify-code", json={"email": "person@example.com", "code": code})
    assert duplicate.status_code == 401


@pytest.mark.asyncio
async def test_wrong_code_is_rejected(monkeypatch):
    monkeypatch.setattr(auth_routes, "_send_code", lambda *_: None)
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        await client.post("/auth/request-code", json={"email": "person@example.com"})
        response = await client.post("/auth/verify-code", json={"email": "person@example.com", "code": "000000000"})
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_chat_requires_authentication():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/chat", json={"message": "hello"})
    assert response.status_code == 401
