from flask import Flask, jsonify, send_from_directory
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from functools import lru_cache
import requests

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

# Location configuration
LATITUDE = 28.5383
LONGITUDE = -81.3792
TIMEZONE = "America/New_York"
LOCATION = "Orlando, Florida"

TZ = ZoneInfo(TIMEZONE)
HEBCAL = "https://www.hebcal.com"


@lru_cache(maxsize=16)
def get_zmanim(date):
    response = requests.get(
        f"{HEBCAL}/zmanim",
        params={
            "cfg": "json",
            "latitude": LATITUDE,
            "longitude": LONGITUDE,
            "tzid": TIMEZONE,
            "date": date
        },
        timeout=10
    )
    response.raise_for_status()
    return response.json()["times"]


@lru_cache(maxsize=16)
def get_hebrew_date(date):
    response = requests.get(
        f"{HEBCAL}/converter",
        params={
            "cfg": "json",
            "date": date,
            "g2h": 1
        },
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def format_time(value):
    return datetime.fromisoformat(value).astimezone(
        TZ
    ).strftime("%I:%M %p").lstrip("0")


@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/api/status")
def status():

    now = datetime.now(TZ)
    today = now.date().isoformat()

    result = {
        "status": "online",
        "location": LOCATION,
        "timezone": TIMEZONE,
        "date": today,
        "time": now.strftime("%I:%M %p"),
        "hebrew_date": "Unavailable",
        "hebrew_script": "",
        "sunset": "Unavailable",
        "candle_lighting": "Unavailable",
        "lighting_note": "",
        "night": 0
    }

    try:
        times = get_zmanim(today)

        sunset = datetime.fromisoformat(
            times["sunset"]
        ).astimezone(TZ)

        result["sunset"] = format_time(
            times["sunset"]
        )

        # Hebrew calendar changes at sunset.
        effective_date = now.date()

        if now >= sunset:
            effective_date += timedelta(days=1)

        hebrew = get_hebrew_date(
            effective_date.isoformat()
        )

        result["hebrew_date"] = (
            f"{hebrew['hd']} "
            f"{hebrew['hm']} "
            f"{hebrew['hy']}"
        )

        result["hebrew_script"] = hebrew["hebrew"]

        # Determine tonight's Hanukkah night.
        tomorrow = get_hebrew_date(
            (now.date() + timedelta(days=1)).isoformat()
        )

        night = 0

        for event in tomorrow.get("events", []):
            if event.startswith("Chanukah day "):
                night = int(event.split()[-1])
                break

        if not 1 <= night <= 8:
            night = 0

        result["night"] = night

        # Determine local lighting time.
        if night > 0:

            if now.weekday() == 4:
                lighting = sunset - timedelta(minutes=18)
                note = "Before Shabbat"

            elif now.weekday() == 5:
                lighting = sunset + timedelta(minutes=42)
                note = "After Shabbat"

            else:
                lighting = sunset
                note = "At Sunset"

            result["candle_lighting"] = (
                lighting.strftime("%I:%M %p").lstrip("0")
            )

            result["lighting_timestamp"] = (
                lighting.isoformat()
            )

            result["lighting_note"] = note

        else:
            result["candle_lighting"] = "No lighting tonight"

    except Exception as error:
        result["calendar_error"] = str(error)

    return jsonify(result)


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
