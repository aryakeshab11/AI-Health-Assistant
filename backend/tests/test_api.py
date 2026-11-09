import pytest
from httpx import AsyncClient

import app.main as main_module


@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(app=main_module.app, base_url="http://test") as ac:
        response = await ac.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_chat_requires_auth():
    async with AsyncClient(app=main_module.app, base_url="http://test") as ac:
        response = await ac.post("/chat", json={"message": "hello"})
        assert response.status_code == 401


@pytest.mark.asyncio
async def test_chat_endpoint_requires_message():
    async with AsyncClient(app=main_module.app, base_url="http://test") as ac:
        response = await ac.post("/chat", json={"message": "   "})
        assert response.status_code == 400
