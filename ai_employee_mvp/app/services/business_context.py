from app.config import settings
from app.models.schemas import BusinessContext


class BusinessContextService:
    """
    In MVP this is static/in-code.
    Later it should come from onboarding storage or DB.
    """

    def get_context(self, business_id: str) -> BusinessContext:
        return BusinessContext(
            business_id=business_id,
            business_name="Demo Business",
            business_type="general_services",
            language="ar",
            timezone=settings.default_timezone,
            knowledge_text=(
                "هذا البزنس يستقبل استفسارات العملاء عبر واتساب. "
                "الهدف من الرد هو الرد بشكل مهني ومختصر وواضح. "
                "إذا سأل العميل عن السعر، اشرح أن التفاصيل تختلف حسب الخدمة واطلب منه الانتظار للتواصل. "
                "إذا طلب حجزًا أو طلبًا، أكد استلام الطلب واذكر أنه سيتم التواصل معه قريبًا. "
                "إذا كانت الرسالة مجرد اهتمام أو سؤال أولي، اعتبرها lead أو question حسب السياق."
            ),
            notify_enabled=True,
            auto_reply_enabled=True,
            notify_for_intents=["lead", "booking", "order", "question"],
            prohibited_topics=["medical diagnosis", "legal guarantee"],
        )
