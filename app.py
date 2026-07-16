from flask import Flask, render_template, request

from models import BookingRequest, TABLE_TYPES
from services import BookingService, BookingStore, GoogleSheetsExporter

app = Flask(__name__)

store = BookingStore()
service = BookingService(store=store, exporter=GoogleSheetsExporter())


@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    error = None

    if request.method == "POST":
        try:
            booking = BookingRequest.from_form(request.form)
            result = service.submit(booking)
            if result["exported_to_sheets"]:
                message = "Booking saved and sent to Google Sheets."
            else:
                message = "Booking saved. Google Sheets export is not configured."
        except ValueError as exc:
            error = str(exc)

    return render_template(
        "index.html",
        table_types=TABLE_TYPES,
        bookings=store.all(),
        message=message,
        error=error,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
