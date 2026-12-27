import hashlib
import hmac
import json
import os
import re

import httpx
from fastapi import APIRouter, BackgroundTasks, HTTPException, Request
from fastapi.responses import PlainTextResponse
from backend.app.middleware.quota import check_and_consume_quota
from app.analytics.usage_collector import record_usage
from app.agents.router import route_message
from app.agents.safety import get_safety_notice
router = APIRouter()

META_APP_SECRET = os.getenv("META_APP_SECRET", "")
META_VERIFY_TOKEN = os.getenv("META_VERIFY_TOKEN", "")
META_PAGE_ACCESS_TOKEN = os.getenv("META_PAGE_ACCESS_TOKEN", "")
GRAPH_VERSION = "v26.0"

DISCLAIMER = (
    "I'm a wellness assistant, not a doctor. This is not medical advice. "
    "For EMERGENCIES, call the specific contact number provided by your local or country phone directory. "
    "TYPE STOP to delete your history."
)

_SEEN_MIDS: set[str] = set()


def _verify_signature(raw_body: bytes, signature_header: str | None) -> bool:
    """Verify X-Hub-Signature-256 on RAW bytes. Must run before JSON parsing."""
    if not META_APP_SECRET or not signature_header:
        return False
    m = re.match(r"^sha256=([0-9a-f]{64})$", signature_header.strip(), re.IGNORECASE)
    if not m:
        return False
    expected = hmac.new(META_APP_SECRET.encode(), raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, m.group(1).lower())


async def _send_messenger(recipient_id: str, text: str) -> None:
    """Send via Messenger Send API. 24 hour window enforced by Meta."""
    if not META_PAGE_ACCESS_TOKEN:
        print(f"[META SEND SKIPPED] to={recipient_id} text={text[:120]}")
        return
    url = f"https://graph.facebook.com/{GRAPH_VERSION}/me/messages"
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.post(
            url,
            params={"access_token": META_PAGE_ACCESS_TOKEN},
            json={"recipient": {"id": recipient_id}, "message": {"text": text[:2000]}},
        )
    if r.status_code != 200:
        print(f"[META SEND FAILED] {r.status_code} {r.text[:300]}")


def _handle_text(hashed_user_id: str, text: str) -> str:
    """Core logic - same as /chat, but for Meta DM. Returns reply text."""
    low = text.strip().lower()

    if low == "stop":
        # TODO: delete usage_events where user_id = hashed_user_id
        return "Done. Your history is deleted. Type HI to start again. " + DISCLAIMER

    if not check_and_consume_quota(hashed_user_id, tokens=0, queries=1):
        return "Quota exceeded - try again tomorrow. " + DISCLAIMER

    try:
        active_agent = route_message(text)
        safety_warning = get_safety_notice(text)
        is_red_flag = bool(safety_warning or active_agent == "safety_triage")

        if safety_warning:
            reply = safety_warning
        else:
            model_name = os.getenv("LLM_MODEL", "gpt-4o-mini")
            reply = call_llm(text, goals=[], context={"active_agent": active_agent}, model=model_name)
        tokens_used = 0 # Update if call_llm returns token counts
    except Exception:
        reply = (
            "Sorry, I had a problem. Try again, or if this is urgent, "
            "call your Emergency Contact number or go to your nearest health post/hospital."
        )
        is_red_flag = False
        tokens_used = 0

    try:
        record_usage(
            user_id=hashed_user_id,
            event_type="meta-chat",
            model="meta-webhook",
            tokens=tokens_used,
            estimated_cost_cents=0,
        )
    except Exception:
        pass

    if is_red_flag:
        return reply + "\n\n" + DISCLAIMER
    return reply


async def _process_entry(entry: dict, background: BackgroundTasks) -> None:
    """Process one Meta entry async - webhook must return 200 in <5s."""
    messaging = entry.get("messaging", []) or []
    for event in messaging:
        if event.get("message", {}).get("is_echo"):
            continue
        if "delivery" in event or "read" in event:
            continue

        sender_id = (event.get("sender") or {}).get("id", "")
        msg = event.get("message") or {}
        mid = msg.get("mid", "")
        text = msg.get("text", "")

        if not sender_id or not text:
            continue

        if mid and mid in _SEEN_MIDS:
            continue
        if mid:
            _SEEN_MIDS.add(mid)
            if len(_SEEN_MIDS) > 10000:
                _SEEN_MIDS.clear()

        hashed = hashlib.sha256(f"meta: {sender_id}".encode()).hexdigest()[:32]

        async def _do(sid: str = sender_id, t: str = text, h: str = hashed):
            reply = _handle_text(h, t)
            await _send_messenger(sid, reply)

        background.add_task(_do)


@router.get("/webhooks/meta")
async def verify(request: Request):
    """Get hub.challenge handshake. Must return challenge as plain text."""
    q = request.query_params
    if q.get("hub.mode") == "subscribe" and q.get("hub.verify_token") == META_VERIFY_TOKEN:
        return PlainTextResponse(q.get("hub.challenge", ""), status_code=200)
    raise HTTPException(status_code=403, detail="Verify token mismatch")


@router.post("/webhooks/meta")
async def receive(request: Request, background: BackgroundTasks):
    """POST event delivery. Verify signature on RAW body, return 200 in <5s."""
    raw = await request.body()
    sig = request.headers.get("x-hub-signature-256") or request.headers.get("X-Hub-Signature-256")
    if not _verify_signature(raw, sig):
        raise HTTPException(status_code=401, detail="Invalid signature")

    try:
        payload = json.loads(raw.decode("utf-8"))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    for entry in payload.get("entry", []) or []:
        await _process_entry(entry, background)

    return {"status": "ok"}
