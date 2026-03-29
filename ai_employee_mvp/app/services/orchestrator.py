from __future__ import annotations
from app.logger import logger
from datetime import datetime, timezone

from app.models.schemas import NormalizedMessage, ProcessingRecord
from app.services.action_engine import ActionEngine
from app.services.business_context import BusinessContextService
from app.services.event_mapper import EventMapper
from app.services.gemini_analysis import GeminiAnalysisService
from app.services.google_sheets import GoogleSheetsService
from app.services.notifications import NotificationService
from app.services.whatsapp_sender import WhatsAppSender


class MessageOrchestrator:
    def __init__(self) -> None:
        self.context_service = BusinessContextService()
        self.analysis_service = GeminiAnalysisService()
        self.event_mapper = EventMapper()
        self.action_engine = ActionEngine()
        self.sheets_service = GoogleSheetsService()
        self.notification_service = NotificationService()
        self.whatsapp_sender = WhatsAppSender()

        def process(self, normalized: NormalizedMessage) -> dict:
            logger.info(
                f"Processing message | business={normalized.business_id} | customer={normalized.customer_contact}")
            try:
                context = self.context_service.get_context(normalized.business_id)
            analysis = self.analysis_service.analyze(normalized, context)
            event = self.event_mapper.map_event(analysis)
            plan = self.action_engine.build_plan(normalized, context, event)
    #def process(self, normalized: NormalizedMessage) -> dict:
        #context = self.context_service.get_context(normalized.business_id)
        #analysis = self.analysis_service.analyze(normalized, context)
        #event = self.event_mapper.map_event(analysis)
        #plan = self.action_engine.build_plan(normalized, context, event)

        record = ProcessingRecord(
            message_id=ProcessingRecord.create_message_id(normalized),
            received_at=datetime.now(timezone.utc).isoformat(),
            business_id=normalized.business_id,
            channel=normalized.channel,
            customer_name=normalized.customer_name,
            customer_contact=normalized.customer_contact,
            message_text=normalized.message_text,
            detected_intent=event.intent,
            event_type=event.event_type,
            confidence=event.confidence,
            summary=event.summary,
            notification_status="pending",
            reply_status="pending",
            processing_status="processing",
        )

        if plan.should_save:
            self.sheets_service.append_event_row(normalized, event, record)

        if plan.should_notify:
            record.notification_status = self.notification_service.send(plan.notification_text)
        else:
            record.notification_status = "skipped"

        if plan.should_reply:
            record.reply_status = self.whatsapp_sender.send_text(normalized.customer_contact, plan.reply_text)
        else:
            record.reply_status = "skipped"

        record.processing_status = "completed"

        return {
            "message_id": record.message_id,
            "intent": record.detected_intent,
            "event_type": record.event_type,
            "notification_status": record.notification_status,
            "reply_status": record.reply_status,
            "processing_status": record.processing_status,
        }
        except Exception as e:
        logger.error(f"Orchestrator failed | error={e}")
        return {"processing_status": "failed", "error": str(e)}
