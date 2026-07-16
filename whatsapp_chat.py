import re
from typing import Optional

from models import BookingRequest, TABLE_TYPES

_CHAT_PATTERNS = [
    re.compile(r"^\[(?P<timestamp>[^\]]+)\]\s+(?P<name>[^:]+):\s+(?P<message>.+)$"),
    re.compile(r"^(?P<timestamp>.+?)\s-\s(?P<name>[^:]+):\s(?P<message>.+)$"),
]
_DATE_PATTERN = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
_TABLE_PATTERN = re.compile(r"(\d+)\s*(strategy|rpg|tcg)\b", re.IGNORECASE)


def parse_chat_line(line: str) -> Optional[dict]:
    for pattern in _CHAT_PATTERNS:
        match = pattern.match(line.strip())
        if match:
            data = match.groupdict()
            data["name"] = data["name"].strip()
            data["message"] = data["message"].strip()
            return data
    return None


def extract_booking_request(parsed_line: dict) -> Optional[BookingRequest]:
    message = parsed_line["message"]
    if "book" not in message.lower():
        return None

    date_match = _DATE_PATTERN.search(message)
    if not date_match:
        return None

    table_counts = {table_type: 0 for table_type in TABLE_TYPES}
    for qty, table_type in _TABLE_PATTERN.findall(message):
        table_counts[table_type.lower()] += int(qty)

    if sum(table_counts.values()) <= 0:
        return None

    return BookingRequest(
        name=parsed_line["name"],
        contact=parsed_line["name"],
        play_date=date_match.group(1),
        table_counts=table_counts,
    )


def generate_reply(booking: BookingRequest) -> str:
    return (
        f"Thanks {booking.name}, your booking for {booking.play_date} is received: "
        f"strategy={booking.table_counts['strategy']}, "
        f"rpg={booking.table_counts['rpg']}, "
        f"tcg={booking.table_counts['tcg']} "
        f"(total {booking.total_tables})."
    )


def process_chat_line(line: str) -> Optional[tuple[BookingRequest, str]]:
    parsed = parse_chat_line(line)
    if not parsed:
        return None
    booking = extract_booking_request(parsed)
    if not booking:
        return None
    return booking, generate_reply(booking)
