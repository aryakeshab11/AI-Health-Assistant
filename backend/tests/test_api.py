import pytest
from httpx import ASGITransport, AsyncClient

import app.main as main_module


@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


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
