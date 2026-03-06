import hashlib
import hmac
import json
import logging
from datetime import datetime

from fastapi import APIRouter, Header, Request

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])

logger = logging.getLogger("hcp_webhooks")

# In-memory store for received webhook events (for debugging/inspection)
webhook_events: list[dict] = []
MAX_STORED_EVENTS = 500


def verify_signature(payload: bytes, signature: str | None, secret: str | None) -> bool:
    if not secret or not signature:
        return True  # Skip verification if no secret configured
    computed = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(computed, signature)


@router.post("/hcp")
async def receive_hcp_webhook(
    request: Request,
    x_housecallpro_signature: str | None = Header(None),
):
    """
    Receives all HouseCallPro webhook events.
    Events are stored in memory for inspection via GET /webhooks/events.
    """
    body = await request.body()
    payload = json.loads(body)

    event = {
        "received_at": datetime.utcnow().isoformat(),
        "event_type": payload.get("event", "unknown"),
        "payload": payload,
    }

    webhook_events.insert(0, event)
    if len(webhook_events) > MAX_STORED_EVENTS:
        webhook_events.pop()

    logger.info(f"Webhook received: {event['event_type']}")

    return {"status": "received", "event_type": event["event_type"]}


@router.get("/events")
async def list_webhook_events(
    event_type: str | None = None,
    limit: int = 50,
):
    """
    List recently received webhook events. Optionally filter by event_type.
    """
    events = webhook_events
    if event_type:
        events = [e for e in events if e["event_type"] == event_type]
    return {"events": events[:limit], "total": len(events)}


@router.delete("/events")
async def clear_webhook_events():
    """Clear all stored webhook events."""
    webhook_events.clear()
    return {"status": "cleared"}
