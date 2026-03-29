from fastapi import APIRouter, BackgroundTasks, HTTPException, Query, Request
from fastapi.responses import JSONResponse, PlainTextResponse

from app.config import settings
from app.logger import logger
from app.services.normalizer import WhatsAppNormalizer
from app.services.orchestrator import MessageOrchestrator

router = APIRouter(prefix="/webhooks/whatsapp", tags=["whatsapp"])


@router.get("")
def verify_webhook(
    hub_mode: str = Query(alias="hub.mode"),
    hub_verify_token: str = Query(alias="hub.verify_token"),
    hub_challenge: str = Query(alias="hub.challenge"),
):
    if hub_mode == "subscribe" and hub_verify_token == settings.whatsapp_verify_token:
        return PlainTextResponse(content=hub_challenge)
    raise HTTPException(status_code=403, detail="Webhook verification failed")


def process_messages_in_background(normalized_messages: list):
    orchestrator = MessageOrchestrator()
    for message in normalized_messages:
        if not message.message_text:
            continue
        try:
            orchestrator.process(message)
        except Exception as e:
            logger.error(f"Background processing failed | error={e}")


@router.post("")
async def receive_whatsapp_webhook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    normalizer = WhatsAppNormalizer()
    normalized_messages = normalizer.normalize(payload)

    # Reply to WhatsApp immediately ✅
    # Then process in background
    background_tasks.add_task(process_messages_in_background, normalized_messages)

    logger.info(f"Webhook received | messages={len(normalized_messages)}")
    return JSONResponse({"status": "ok", "received": len(normalized_messages)})