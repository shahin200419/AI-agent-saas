from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from app.models.schemas import NormalizedMessage


class WhatsAppNormalizer:
    def normalize(self, payload: dict[str, Any]) -> list[NormalizedMessage]:
        messages: list[NormalizedMessage] = []
        entries = payload.get("entry", [])

        for entry in entries:
            changes = entry.get("changes", [])
            for change in changes:
                value = change.get("value", {})
                contacts = value.get("contacts", [])
                contact_map = {
                    c.get("wa_id", ""): c.get("profile", {}).get("name", "Unknown") for c in contacts
                }

                for message in value.get("messages", []):
                    if message.get("type") != "text":
                        continue

                    customer_id = message.get("from", "")
                    customer_name = contact_map.get(customer_id, "Unknown")
                    text_body = message.get("text", {}).get("body", "").strip()
                    timestamp = message.get("timestamp")
                    if timestamp:
                        timestamp_iso = datetime.fromtimestamp(int(timestamp), tz=timezone.utc).isoformat()
                    else:
                        timestamp_iso = datetime.now(timezone.utc).isoformat()

                    messages.append(
                        NormalizedMessage(
                            channel="whatsapp",
                            business_id="default_business",
                            conversation_id=customer_id,
                            customer_id=customer_id,
                            customer_name=customer_name,
                            customer_contact=customer_id,
                            message_text=text_body,
                            timestamp=timestamp_iso,
                            raw_payload=message,
                        )
                    )

        return messages
