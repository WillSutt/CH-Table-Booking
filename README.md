# CH-Table-Booking

A minimal MVC table-booking webapp for Clubhouse.

## Features
- 3 table types available per night: `strategy`, `rpg`, `tcg`
- Users can request more than one table (including mixed types)
- Booking request is shown on the frontend immediately
- Optional Google Sheets output via webhook (`GOOGLE_SHEETS_WEBHOOK_URL`)
- WhatsApp chat-line parser for extracting booking requests and creating replies

## Run locally
```bash
python -m pip install -r requirements.txt
python app.py
```
Open `http://localhost:8000`.

## Google Sheets output
Set an Apps Script/Webhook endpoint:
```bash
export GOOGLE_SHEETS_WEBHOOK_URL="https://script.google.com/macros/s/.../exec"
```

## WhatsApp parser usage
The parser supports common exported line formats like:
- `[16/07/2026, 18:05] Jordan: book 2 strategy and 1 rpg on 2026-07-20`
- `16/07/2026, 18:05 - Jordan: book 1 tcg on 2026-07-20`

Use `process_chat_line(...)` from `whatsapp_chat.py` to parse, extract booking data, and produce a reply message.

## Tests
```bash
python -m unittest discover -s tests -q
```
