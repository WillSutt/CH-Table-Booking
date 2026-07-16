import json
import os
from datetime import datetime, timezone
from typing import List
from urllib import request

from models import BookingRequest


class BookingStore:
    def __init__(self):
        self._bookings: List[BookingRequest] = []

    def add(self, booking: BookingRequest):
        self._bookings.append(booking)

    def all(self):
        return list(self._bookings)


class GoogleSheetsExporter:
    """Exports bookings to a Google Apps Script webhook URL if configured."""

    def __init__(self, webhook_url: str | None = None):
        self.webhook_url = webhook_url or os.getenv("GOOGLE_SHEETS_WEBHOOK_URL")

    def export(self, booking: BookingRequest) -> bool:
        if not self.webhook_url:
            return False

        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            **booking.as_dict(),
        }
        body = json.dumps(payload).encode("utf-8")
        req = request.Request(
            self.webhook_url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=5):
                return True
        except Exception:
            return False


class BookingService:
    def __init__(self, store: BookingStore, exporter: GoogleSheetsExporter):
        self.store = store
        self.exporter = exporter

    def submit(self, booking: BookingRequest):
        self.store.add(booking)
        exported = self.exporter.export(booking)
        return {
            "booking": booking,
            "exported_to_sheets": exported,
        }
