from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Literal


IntentType = Literal["lead", "question", "booking", "order", "unknown"]
EventType = Literal[
    "lead_captured",
    "question_received",
    "booking_requested",
    "order_requested",
    "unknown_message",
]
SheetTarget = Literal["Leads", "Questions", "Bookings", "Orders", "Unknown"]


@dataclass
class NormalizedMessage:
    channel: str
    business_id: str
    conversation_id: str
    customer_id: str
    customer_name: str
    customer_contact: str
    message_text: str
    timestamp: str
    raw_payload: dict[str, Any] = field(default_factory=dict)


@dataclass
class BusinessContext:
    business_id: str
    business_name: str
    business_type: str
    language: str
    timezone: str
    knowledge_text: str
    notify_enabled: bool
    auto_reply_enabled: bool
    notify_for_intents: list[str]
    prohibited_topics: list[str]


@dataclass
class AIAnalysisResult:
    intent: IntentType
    summary: str
    confidence: float
    should_save: bool
    should_notify: bool
    should_reply: bool
    reply_text: str
    extracted_fields: dict[str, Any]
    reasoning: str


@dataclass
class BusinessEvent:
    event_type: EventType
    sheet_target: SheetTarget
    intent: IntentType
    summary: str
    confidence: float
    should_save: bool
    should_notify: bool
    should_reply: bool
    reply_text: str
    extracted_fields: dict[str, Any]


@dataclass
class ActionPlan:
    should_save: bool
    should_notify: bool
    should_reply: bool
    sheet_target: SheetTarget
    notification_text: str
    reply_text: str


@dataclass
class ProcessingRecord:
    message_id: str
    received_at: str
    business_id: str
    channel: str
    customer_name: str
    customer_contact: str
    message_text: str
    detected_intent: str
    event_type: str
    confidence: float
    summary: str
    notification_status: str
    reply_status: str
    processing_status: str

    @staticmethod
    def create_message_id(normalized: NormalizedMessage) -> str:
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
        return f"{normalized.business_id}-{normalized.customer_id}-{timestamp}"
