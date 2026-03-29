from __future__ import annotations
from app.logger import logger
import httpx

from app.config import settings


class NotificationService:
    def send(self, text: str) -> str:
        logger.info(f"Sending notification | text={text[:60]}")  # ← HERE

        if settings.notification_mode == "console":
            print("[NOTIFICATION]", text)
            return "sent_console"

        if settings.notification_mode == "whatsapp" and settings.notification_whatsapp_to:
            url = (
                f"https://graph.facebook.com/{settings.whatsapp_api_version}/"
                f"{settings.whatsapp_phone_number_id}/messages"
            )
            headers = {
                "Authorization": f"Bearer {settings.whatsapp_access_token}",
                "Content-Type": "application/json",
            }
            payload = {
                "messaging_product": "whatsapp",
                "to": settings.notification_whatsapp_to,
                "type": "text",
                "text": {"body": text},
            }
            with httpx.Client(timeout=30.0) as client:
                try:
                    response = client.post(url, headers=headers, json=payload)
                    response.raise_for_status()
                    return "sent_whatsapp"
                except Exception as e:
                    logger.error(f"Notification failed | error={e}")
                    return "failed"
        return "skipped"
