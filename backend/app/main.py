from __future__ import annotations

import os
from contextlib import asynccontextmanager
from typing import Any

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.agents.router import route_message
from app.agents.safety import get_safety_notice
from app.auth import require_api_auth
from app.auth_routes import router as auth_router
from app.database import init_database
from app.llm import call_llm
from app.qa import router as qa_router
from app.voice import router as voice_router
from app.api.meta_webhook import router as meta_webhook_router



@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_database()
    yield


app = FastAPI(title="AI-Health-Assistant API", version="0.3.0", lifespan=lifespan)
allowed_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)
app.include_router(auth_router)
app.include_router(qa_router)
app.include_router(voice_router)
app.include_router(meta_webhook_router)


class ChatRequest(BaseModel):
    message: str = Field(max_length=8000)
    goals: list[str] = Field(default_factory=list, max_length=30)
    context: dict[str, Any] | None = None
    user_profile: dict[str, Any] | None = None
    selected_agent: str | None = None


class ChatResponse(BaseModel):
    reply: str
    model: str
    active_agent: str
    safety_warning: str | None = None


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "AI-Health-Assistant API"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, _principal: dict = Depends(require_api_auth)) -> ChatResponse:
    message = request.message.strip()
    if not message:
        raise HTTPException(status_code=400, detail="Message is required.")

    active_agent = route_message(message, selected_agent=request.selected_agent, user_profile=request.user_profile)
    safety_warning = get_safety_notice(message)
    model_name = os.getenv("LLM_MODEL", "gpt-4o-mini")
    if safety_warning:
        reply = safety_warning
        active_agent = "safety_triage"
    else:
        context = dict(request.context or {})
        context["user_profile"] = request.user_profile or {}
        context["active_agent"] = active_agent
        reply = call_llm(message, goals=request.goals, context=context, model=model_name)

    return ChatResponse(reply=reply, model=model_name, active_agent=active_agent, safety_warning=safety_warning)
