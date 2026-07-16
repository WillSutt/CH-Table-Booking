import unittest

from models import BookingRequest
from whatsapp_chat import parse_chat_line, process_chat_line


class BookingRequestTests(unittest.TestCase):
    def test_from_form_accepts_multiple_table_types(self):
        booking = BookingRequest.from_form(
            {
                "name": "Alex",
                "contact": "alex@example.com",
                "play_date": "2026-07-20",
                "strategy": "2",
                "rpg": "1",
                "tcg": "0",
            }
        )

        self.assertEqual(booking.total_tables, 3)
        self.assertEqual(booking.table_counts["strategy"], 2)
        self.assertEqual(booking.table_counts["rpg"], 1)

    def test_from_form_rejects_zero_tables(self):
        with self.assertRaises(ValueError):
            BookingRequest.from_form(
                {
                    "name": "Alex",
                    "contact": "alex@example.com",
                    "play_date": "2026-07-20",
                    "strategy": "0",
                    "rpg": "0",
                    "tcg": "0",
                }
            )


class WhatsAppParserTests(unittest.TestCase):
    def test_parse_chat_line(self):
        parsed = parse_chat_line("[16/07/2026, 18:05] Jordan: book 2 strategy and 1 rpg on 2026-07-20")
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["name"], "Jordan")

    def test_process_chat_line_returns_booking_and_reply(self):
        result = process_chat_line("[16/07/2026, 18:05] Jordan: book 2 strategy and 1 rpg on 2026-07-20")
        self.assertIsNotNone(result)
        booking, reply = result

        self.assertEqual(booking.play_date, "2026-07-20")
        self.assertEqual(booking.total_tables, 3)
        self.assertIn("Thanks Jordan", reply)


if __name__ == "__main__":
    unittest.main()
