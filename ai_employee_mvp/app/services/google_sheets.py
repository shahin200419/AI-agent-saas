from __future__ import annotations

from typing import Any

import gspread
from google.oauth2.service_account import Credentials

from app.config import settings
from app.models.schemas import BusinessEvent, NormalizedMessage, ProcessingRecord


class GoogleSheetsService:
    def __init__(self) -> None:
        self._client = None

    def _get_client(self):
        if self._client is None:
            scopes = [
                "https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive",
            ]
            credentials = Credentials.from_service_account_file(
                settings.google_service_account_json_path,
                scopes=scopes,
            )
            self._client = gspread.authorize(credentials)
        return self._client

    def append_event_row(
        self,
        normalized: NormalizedMessage,
        event: BusinessEvent,
        record: ProcessingRecord,
    ) -> None:
        client = self._get_client()
        spreadsheet = client.open_by_key(settings.google_sheet_id)
        worksheet = spreadsheet.worksheet(event.sheet_target)
        worksheet.append_row(
            [
                record.message_id,
                normalized.timestamp,
                normalized.customer_name,
                normalized.customer_contact,
                normalized.message_text,
                event.intent,
                event.event_type,
                event.summary,
                event.confidence,
                str(event.extracted_fields),
                record.processing_status,
            ],
            value_input_option="USER_ENTERED",
        )
