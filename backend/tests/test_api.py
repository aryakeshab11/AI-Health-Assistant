from __future__ import annotations

import pytest
from httpx import ASGITransport, AsyncClient

import app.main as main_module
from app.network_baseline import BaselineMonitor
from app.tx import TransactionError, managed_transaction


@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_chat_endpoint_returns_frontend_contract(monkeypatch):
    monkeypatch.setattr(main_module, "call_llm", lambda message, goals=None, context=None, model=None: "fake-reply")
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.post(
            "/chat",
            json={
                "message": "Can you help me plan a walk?",
                "goals": ["movement"],
                "user_profile": {"health_focus": "zuna", "timezone": "UTC"},
                "selected_agent": "zuna",
            },
        )
    assert response.status_code == 200
    assert response.json() == {
        "reply": "fake-reply",
        "model": "gpt-4o-mini",
        "active_agent": "zuna",
        "safety_warning": None,
    }


@pytest.mark.asyncio
async def test_urgent_symptoms_bypass_llm(monkeypatch):
    def fail_if_called(*args, **kwargs):
        raise AssertionError("LLM must not handle emergency symptoms")

    monkeypatch.setattr(main_module, "call_llm", fail_if_called)
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.post(
            "/chat", json={"message": "I have chest pain and trouble breathing", "selected_agent": "zuna"}
        )
    assert response.status_code == 200
    assert response.json()["active_agent"] == "safety_triage"
    assert "seek immediate medical attention" in response.json()["reply"].lower()
    assert response.json()["safety_warning"]


@pytest.mark.asyncio
async def test_chat_endpoint_requires_message():
    async with AsyncClient(transport=ASGITransport(app=main_module.app), base_url="http://test") as client:
        response = await client.post("/chat", json={"message": "   "})
    assert response.status_code == 400
