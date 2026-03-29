from app.models.schemas import AIAnalysisResult, BusinessEvent


class EventMapper:
    def map_event(self, analysis: AIAnalysisResult) -> BusinessEvent:
        event_map = {
            "lead": ("lead_captured", "Leads"),
            "question": ("question_received", "Questions"),
            "booking": ("booking_requested", "Bookings"),
            "order": ("order_requested", "Orders"),
            "unknown": ("unknown_message", "Unknown"),
        }
        event_type, sheet_target = event_map.get(analysis.intent, ("unknown_message", "Unknown"))

        return BusinessEvent(
            event_type=event_type,
            sheet_target=sheet_target,
            intent=analysis.intent,
            summary=analysis.summary,
            confidence=analysis.confidence,
            should_save=analysis.should_save,
            should_notify=analysis.should_notify,
            should_reply=analysis.should_reply,
            reply_text=analysis.reply_text,
            extracted_fields=analysis.extracted_fields,
        )
