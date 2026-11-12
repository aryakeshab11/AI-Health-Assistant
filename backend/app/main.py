from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.auth import require_api_auth
from app.llm import call_llm
from app.qa import router as qa_router
from app.security_middleware import configure_app_security

app = FastAPI(title="AI-Health-Coach API", version="0.1.0")

origins = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)
configure_app_security(app)
app.include_router(qa_router)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    goals: List[str] = Field(default_factory=list, max_length=30)
    context: Optional[Dict[str, Any]] = None


class ChatResponse(BaseModel):
    reply: str
    model: str


@app.get("/health")
def health_check() -> Dict[str, str]:
    return {"status": "ok", "service": "AI-Health-Coach API"}


@app.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    _principal: Dict[str, Any] = Depends(require_api_auth),
) -> ChatResponse:
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message is required.")

    model_name = os.getenv("LLM_MODEL", "gpt-4o-mini")
    reply = call_llm(
        request.message.strip(),
        goals=request.goals,
        context=request.context,
        model=model_name,
    )
    return ChatResponse(reply=reply, model=model_name)
