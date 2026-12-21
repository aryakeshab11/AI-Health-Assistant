import os
import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/voice", tags=["voice"])

class RealTimeSessionRequest(BaseModel):
    language: str = "auto"
    focus: str = "General Wellness"
    goals: str = ""
    mood: str | None = None

<<<<<<< HEAD
def build_voice_instructions(req: RealTimeSessionRequest) -> str:
=======
def build_voice_instructions(req: RealtimeSessionRequest) -> str:
>>>>>>> 779afd4 (voice.py added for realtime language support)
    lang_rule = (
        "Detect the language the user speak and reply naturally in that same language."
        if req.language == "auto"
        else f"Always speak and respond in {req.language}."
    )
    return (
        "You are Wellpath, a calm, supportive AI wellness and care-navigation assistant."
        f"{lang_rule} "
        f"Current guidance focus: {req.focus}. "
        f"User goals: {req.goals or 'not specified'}. "
        f"Optional check-in feeling: {req.mood or 'not specified'}. "
        "Ask clear, gentle follow-up questions about how they are feeling, keep spoken turns concise"
        "and easy to follow, never diagnose medical condition, and advise seeking urgent in-person or"
        "emergency care for severe or red-flag symptoms."
    )

@router.post("/session")
async def create_realtime_session(req: RealTimeSessionRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not configured")
    
    model = os.getenv("OPENAI_REALTIME_MODEL", "gpt-realtime-2.1")
    voice = os.getenv("OPENAI_REALTIME_VOICE", "marin")

    payload = {
        "session": {
            "type": "realtime",
            "model": model,
            "audio": {
                "output": {
                    "voice": voice,
                }
            },
            "instructions": build_voice_instructions(req),
        }
    }
    async with httpx.AsyncClient(timeout=20.0) as client:
        resp = await client.post(
            "https://api.openai.com/v1/realtime/client_secrets",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
        )
    if resp.status_code >= 400:
        raise HTTPException(
            status_code=resp.status_code,
            detail=f"Failed to create Realtime session: {resp.text}",
        )
    data = resp.json()
    client_secret = (
        data.get("value")
        or (data.get("client_secret") or {}).get("value")
        or (data.get("session") or {}).get("client_secret", {}).get("value")
    )
    if not client_secret:
        raise HTTPException(
            status_code=502,
            detail="Realtime client_secret missing in OpenAI response",
        )
    return {
        "client_secret": client_secret,
        "model": model,
    }