"""
GPS Speed Tracker — Python Backend
===================================
Serves index.html and relays live location data to a Telegram bot.

Setup:
    pip install flask flask-cors requests

Run:
    python server.py

Then open:  http://localhost:5000
"""

import logging
import time
from datetime import datetime

import requests
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

# ══════════════════════════════════════════════════════════
#  ▶▶  FILL THESE IN  ◀◀
# ══════════════════════════════════════════════════════════
BOT_TOKEN = "8427966607:AAE2s3eGFIqKwDzoowR2d3UJ_sYak1tvhzw"   
CHAT_ID   = "5053114440"    
# ══════════════════════════════════════════════════════════

TELEGRAM_SEND_INTERVAL = 5 * 60     # seconds — must match frontend TG_INTERVAL

# ── logging ────────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-7s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("tracker")

# ── Flask app ──────────────────────────────────────────────────────────────────
app = Flask(__name__, static_folder=".")
CORS(app)   # allow browser on any port to call this server

# ── server state ───────────────────────────────────────────────────────────────
_last_telegram_time: float = 0.0
_total_updates:      int   = 0


# ══════════════════════════════════════════════════════════
#  TELEGRAM HELPERS
# ══════════════════════════════════════════════════════════

def _tg_post(method: str, payload: dict) -> dict:
    """Low-level POST to the Telegram Bot API.  Raises on HTTP errors."""
    url  = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"
    resp = requests.post(url, json=payload, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    if not data.get("ok"):
        raise RuntimeError(f"Telegram API error: {data}")
    return data


def send_message(text: str) -> dict:
    return _tg_post("sendMessage", {
        "chat_id":    CHAT_ID,
        "text":       text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    })


def send_location(lat: float, lon: float) -> dict:
    return _tg_post("sendLocation", {
        "chat_id":   CHAT_ID,
        "latitude":  lat,
        "longitude": lon,
    })


def build_message(lat: float, lon: float,
                  speed: float, accuracy: float,
                  ts: float) -> str:
    dt       = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
    maps_url = f"https://maps.google.com/?q={lat:.6f},{lon:.6f}"

    # Speed description
    if speed < 5:
        spd_icon = "🅿️"
        spd_desc = "Stationary"
    elif speed < 60:
        spd_icon = "🐢"
        spd_desc = "City driving"
    elif speed < 110:
        spd_icon = "🚗"
        spd_desc = "Normal road"
    elif speed < 140:
        spd_icon = "🛣️"
        spd_desc = "Motorway"
    else:
        spd_icon = "⚡"
        spd_desc = "High speed!"

    return (
        f"🚗 <b>Live Location Update</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📍 <b>Coordinates:</b>  {lat:.6f}, {lon:.6f}\n"
        f"{spd_icon} <b>Speed:</b>       {speed:.1f} km/h  <i>({spd_desc})</i>\n"
        f"🎯 <b>Accuracy:</b>    ±{accuracy:.0f} m\n"
        f"🕐 <b>Time:</b>        {dt}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🗺 <a href='{maps_url}'>Open in Google Maps</a>"
    )


# ══════════════════════════════════════════════════════════
#  ROUTES
# ══════════════════════════════════════════════════════════

@app.route("/")
def index():
    """Serve the dashboard HTML."""
    return send_from_directory(".", "index.html")


@app.route("/health")
def health():
    """Simple health-check endpoint."""
    return jsonify({
        "ok":            True,
        "total_updates": _total_updates,
        "last_telegram": datetime.fromtimestamp(_last_telegram_time).isoformat()
                         if _last_telegram_time else None,
        "telegram_configured": (
            BOT_TOKEN != "YOUR_BOT_TOKEN_HERE" and
            CHAT_ID   != "YOUR_CHAT_ID_HERE"
        ),
    })


@app.route("/update", methods=["POST"])
def update():
    """
    Receives JSON from the browser:
        { lat, lon, speed_kmh, accuracy, timestamp }

    Forwards a text message + map pin to Telegram every TELEGRAM_SEND_INTERVAL
    seconds (5 minutes).  Always returns JSON so the browser can update its UI.
    """
    global _last_telegram_time, _total_updates

    # ── parse body ──────────────────────────────────────────
    data = request.get_json(force=True, silent=True)
    if not data:
        return jsonify({"ok": False, "error": "Invalid JSON body"}), 400

    lat      = data.get("lat")
    lon      = data.get("lon")
    speed    = float(data.get("speed_kmh", 0))
    accuracy = float(data.get("accuracy",  0))
    ts       = float(data.get("timestamp", time.time()))

    if lat is None or lon is None:
        return jsonify({"ok": False, "error": "lat/lon missing"}), 400

    _total_updates += 1
    log.info("Update #%d  lat=%.5f  lon=%.5f  speed=%.1f km/h  acc=±%.0fm",
             _total_updates, lat, lon, speed, accuracy)

    # ── rate-limited Telegram send ─────────────────────────
    now           = time.time()
    seconds_since = now - _last_telegram_time
    telegram_sent = False

    if seconds_since >= TELEGRAM_SEND_INTERVAL:
        # Check credentials are configured
        if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE" or CHAT_ID == "YOUR_CHAT_ID_HERE":
            log.warning("Telegram credentials not set — skipping send.")
            return jsonify({
                "ok":           True,
                "telegram_sent": False,
                "reason":       "Telegram credentials not configured in server.py",
            })

        try:
            msg = build_message(lat, lon, speed, accuracy, ts)
            send_message(msg)
            log.info("✅ Telegram message sent")

            send_location(lat, lon)
            log.info("✅ Telegram location pin sent")

            _last_telegram_time = now
            telegram_sent       = True

        except requests.exceptions.ConnectionError:
            log.error("❌ No internet connection — could not reach Telegram")
            return jsonify({"ok": False, "error": "No internet connection"}), 503

        except requests.exceptions.Timeout:
            log.error("❌ Telegram request timed out")
            return jsonify({"ok": False, "error": "Telegram request timed out"}), 504

        except Exception as exc:
            log.error("❌ Telegram error: %s", exc)
            return jsonify({"ok": False, "error": str(exc)}), 500

    else:
        remaining = TELEGRAM_SEND_INTERVAL - seconds_since
        log.debug("Rate-limited: next Telegram send in %.0fs", remaining)

    return jsonify({
        "ok":            True,
        "telegram_sent": telegram_sent,
        "next_send_in":  max(0, TELEGRAM_SEND_INTERVAL - (time.time() - _last_telegram_time)),
        "total_updates": _total_updates,
    })


# ══════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════
if __name__ == "__main__":
    print()
    print("╔══════════════════════════════════════════╗")
    print("║      GPS Speed Tracker  —  Backend       ║")
    print("╠══════════════════════════════════════════╣")
    print("║  Dashboard : http://localhost:5000        ║")
    print("║  Health    : http://localhost:5000/health ║")
    print("╚══════════════════════════════════════════╝")
    print()

    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        log.warning("⚠️  BOT_TOKEN not set — Telegram sends are disabled.")
        log.warning("   Edit server.py and fill in BOT_TOKEN and CHAT_ID.")
    else:
        log.info("✅ Telegram bot configured (token ends …%s)", BOT_TOKEN[-6:])

    app.run(host="0.0.0.0", port=5000, debug=False)
