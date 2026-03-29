from __future__ import annotations

from app.logger import logger

import json
from typing import Any

import google.generativeai as genai

from app.config import settings
from app.models.schemas import AIAnalysisResult, BusinessContext, NormalizedMessage


class GeminiAnalysisService:
    def __init__(self) -> None:
        if settings.gemini_api_key:
            genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel(settings.gemini_model)
# shaheen pleas keep going 
    def analyze(self, normalized: NormalizedMessage, context: BusinessContext) -> AIAnalysisResult:
        logger.info(f"Gemini analyzing | business={normalized.business_id} | text={normalized.message_text[:50]}")
        prompt = self._build_prompt(normalized, context)
        response = self.model.generate_content(
            prompt,
            generation_config={
                "response_mime_type": "application/json",
                "temperature": 0.2,
            },
        )

        try:
            raw_text = response.text.strip()
            data = json.loads(raw_text)
        except Exception as e:
            logger.error(f"Gemini failed | error={e}")
            return AIAnalysisResult(
                intent="unknown",
                summary="Analysis failed",
                confidence=0.0,
                should_save=True,
                should_notify=False,
                should_reply=False,
                reply_text="عذرًا، حدث خطأ. سيتواصل معك فريقنا قريبًا.",
                extracted_fields={},
                reasoning="error",
            )

        return AIAnalysisResult(
            intent=data.get("intent", "unknown"),
            summary=data.get("summary", "No summary"),
            confidence=float(data.get("confidence", 0.0)),
            should_save=bool(data.get("should_save", True)),
            should_notify=bool(data.get("should_notify", True)),
            should_reply=bool(data.get("should_reply", True)),
            reply_text=data.get("reply_text", "شكرًا لتواصلك. تم استلام رسالتك."),
            extracted_fields=data.get("extracted_fields", {}),
            reasoning=data.get("reasoning", ""),
        )

    def _build_prompt(self, normalized: NormalizedMessage, context: BusinessContext) -> str:
        return f"""
You are the structured AI analysis engine for a business AI employee system.

Your task:
1. Understand the customer message.
2. Classify it into exactly one intent from:
   - lead
   - question
   - booking
   - order
   - unknown
3. Return only valid JSON.
4. The reply must be short, professional, and safe.
5. The reply must be in Arabic unless the customer clearly uses another language.
6. Never invent prices, guarantees, or technical facts not in the business context.
7. If uncertain, classify as unknown.

Business context:
- Business name: {context.business_name}
- Business type: {context.business_type}
- Language: {context.language}
- Knowledge: {context.knowledge_text}
- Prohibited topics: {', '.join(context.prohibited_topics) or 'none'}

Customer message:
- Name: {normalized.customer_name}
- Contact: {normalized.customer_contact}
- Text: {normalized.message_text}

Return JSON with this schema exactly:
{{
  "intent": "lead|question|booking|order|unknown",
  "summary": "short summary",
  "confidence": 0.0,
  "should_save": true,
  "should_notify": true,
  "should_reply": true,
  "reply_text": "customer-facing reply",
  "extracted_fields": {{}},
  "reasoning": "very short internal reasoning"
}}
""".strip()
