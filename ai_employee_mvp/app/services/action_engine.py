from app.models.schemas import ActionPlan, BusinessContext, BusinessEvent, NormalizedMessage
from app.logger import logger

class ActionEngine:
    def build_plan(
        self,
        normalized: NormalizedMessage,
        context: BusinessContext,
        event: BusinessEvent,

    ) -> ActionPlan:
        logger.info(f"Building action plan | intent={event.intent} | confidence={event.confidence}")
#plssss gooo
        should_notify = context.notify_enabled and event.should_notify and event.intent in context.notify_for_intents
        should_reply = context.auto_reply_enabled and event.should_reply

        notification_text = (
            f"New {event.intent} received\n"
            f"Customer: {normalized.customer_name}\n"
            f"Contact: {normalized.customer_contact}\n"
            f"Summary: {event.summary}\n"
            f"Message: {normalized.message_text}"
        )

        return ActionPlan(
            should_save=event.should_save,
            should_notify=should_notify,
            should_reply=should_reply,
            sheet_target=event.sheet_target,
            notification_text=notification_text,
            reply_text=event.reply_text,
        )
