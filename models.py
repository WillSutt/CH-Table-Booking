from dataclasses import dataclass
from datetime import date
from typing import Dict

TABLE_TYPES = ("strategy", "rpg", "tcg")


@dataclass(frozen=True)
class BookingRequest:
    name: str
    contact: str
    play_date: str
    table_counts: Dict[str, int]

    @classmethod
    def from_form(cls, form_data):
        name = (form_data.get("name") or "").strip()
        contact = (form_data.get("contact") or "").strip()
        play_date = (form_data.get("play_date") or "").strip()

        if not name:
            raise ValueError("Name is required")
        if not contact:
            raise ValueError("Contact is required")

        try:
            date.fromisoformat(play_date)
        except ValueError as exc:
            raise ValueError("Date must be in YYYY-MM-DD format") from exc

        table_counts = {}
        for table_type in TABLE_TYPES:
            raw_value = form_data.get(table_type, "0")
            value = int(raw_value) if str(raw_value).strip() else 0
            if value < 0:
                raise ValueError("Table quantity cannot be negative")
            table_counts[table_type] = value

        if sum(table_counts.values()) <= 0:
            raise ValueError("At least one table must be booked")

        return cls(name=name, contact=contact, play_date=play_date, table_counts=table_counts)

    @property
    def total_tables(self) -> int:
        return sum(self.table_counts.values())

    def as_dict(self):
        return {
            "name": self.name,
            "contact": self.contact,
            "play_date": self.play_date,
            **self.table_counts,
            "total_tables": self.total_tables,
        }
