╔══════════════════════════════════════════════════════════════╗
║              GPS SPEED TRACKER — README                      ║
║         Live Dashboard + Telegram Location Bot               ║
╚══════════════════════════════════════════════════════════════╝

DESCRIPTION
───────────
A real-time car-style speed dashboard that runs in your browser.
It reads your GPS speed and location, displays it on an animated
instrument cluster (speedometer, tachometer, fuel gauge), and
automatically sends your live location to a Telegram bot every
5 minutes.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

FILES
─────
  server.py         →  Python backend (Flask server + Telegram bot)
  index.html        →  Dashboard UI (open in browser)
  requirements.txt  →  Python dependencies
  README.txt        →  This file

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

REQUIREMENTS
────────────
  • Python 3.8 or higher
  • A modern browser (Chrome, Firefox, Edge)
  • Internet connection
  • A Telegram account

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STEP 1 — GET YOUR TELEGRAM BOT TOKEN
──────────────────────────────────────
  1. Open Telegram
  2. Search for @BotFather
  3. Send:  /newbot
  4. Enter a name  (e.g.  Speed Tracker)
  5. Enter a username ending in "bot"  (e.g.  myspeedtracker_bot)
  6. BotFather sends you a token like:
        7123456789:AAFxxxxxxxxxxxxxxxxxxxxxxxxxx
  7. Copy and save this token

STEP 2 — GET YOUR CHAT ID
──────────────────────────
  1. Open Telegram
  2. Search for @userinfobot
  3. Press Start
  4. It replies instantly:
        Id: 123456789
  5. Copy that number — it is your Chat ID

  NOTE: You must also open your bot and press Start before
  it can send you messages.
  (Search your bot username e.g. @myspeedtracker_bot → Start)

STEP 3 — CONFIGURE server.py
──────────────────────────────
  Open server.py and fill in lines 22–23:

      BOT_TOKEN = "7123456789:AAFxxxxxxxxxxxxxxxxxxxxxxxxxx"
      CHAT_ID   = "123456789"

STEP 4 — INSTALL DEPENDENCIES
───────────────────────────────
  Open a terminal in this folder and run:

      pip install -r requirements.txt

STEP 5 — RUN THE SERVER
────────────────────────
      python server.py

  You will see:
      ╔══════════════════════════════════════════╗
      ║      GPS Speed Tracker  —  Backend       ║
      ╠══════════════════════════════════════════╣
      ║  Dashboard : http://localhost:5000        ║
      ║  Health    : http://localhost:5000/health ║
      ╚══════════════════════════════════════════╝

STEP 6 — OPEN THE DASHBOARD
─────────────────────────────
  Open your browser and go to:

      http://localhost:5000

  • The browser will ask for Location permission → click Allow
  • The speedometer needle moves with your real GPS speed
  • Your location is sent to Telegram every 5 minutes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CHECKING IF EVERYTHING WORKS
──────────────────────────────
  Open this URL while the server is running:

      http://localhost:5000/health

  You should see:
      {
        "ok": true,
        "telegram_configured": true,
        "total_updates": 5,
        "last_telegram": "2026-06-15T10:30:00"
      }

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WHAT THE TELEGRAM MESSAGE LOOKS LIKE
──────────────────────────────────────
  Every 5 minutes you receive:

      🚗 Live Location Update
      ━━━━━━━━━━━━━━━━━━━━
      📍 Coordinates:  9.96694, 76.24033
      🚗 Speed:        58.3 km/h  (Normal road)
      🎯 Accuracy:     ±8 m
      🕐 Time:         2026-06-15 10:30:00
      ━━━━━━━━━━━━━━━━━━━━
      🗺 Open in Google Maps

  Plus a separate map pin you can tap to open in Maps.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DASHBOARD FEATURES
───────────────────
  • Speedometer    0–240 km/h, animated needle, live speed
  • Tachometer     0–8 ×1000 r/min (estimated from speed)
  • Fuel gauge     Static display (72% full by default)
  • LCD panel      Shows ODO counter, outside temp, gear
  • Warning lights Engine, Oil, Battery, TPMS icons
  • GPS status     Green dot = locked, Red = error
  • Telegram dot   Green = sent OK, Amber = waiting
  • Countdown      Shows time until next Telegram send

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

TROUBLESHOOTING
───────────────
  Problem:  Speed stays at 0
  Fix:      GPS speed (p.coords.speed) requires actual movement
            outdoors. It will not work indoors or on desktop PCs.
            Use a phone browser (Chrome on Android works best).

  Problem:  "Location permission denied"
  Fix:      Click the lock icon in your browser address bar
            → Site settings → Location → Allow

  Problem:  Telegram not sending
  Fix:      1. Check BOT_TOKEN and CHAT_ID are correct in server.py
            2. Make sure you pressed Start on your bot in Telegram
            3. Check http://localhost:5000/health for status
            4. Check the terminal for error messages

  Problem:  "Could not reach server"
  Fix:      Make sure python server.py is running first,
            then open http://localhost:5000 (not the HTML file directly)

  Problem:  pip install fails
  Fix:      Try:  pip install -r requirements.txt --break-system-packages
            Or:   python -m pip install -r requirements.txt

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

TIPS
─────
  • Use Chrome on Android for best GPS accuracy
  • Keep the screen on while driving so GPS stays active
  • The server can run on a Raspberry Pi or any PC on the same
    network — change SERVER in index.html to that machine's IP
  • For group tracking, change CHAT_ID to a group chat ID

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
