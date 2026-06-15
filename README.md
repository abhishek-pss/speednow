<div align="center">

# 🚗 GPS Speed Dashboard

**A real-time car instrument cluster in your browser — with live Telegram location tracking**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.1-000000?style=for-the-badge&logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 📸 Preview

> A dark instrument cluster dashboard with three gauges — speedometer (centre), tachometer (left), and fuel gauge (right) — styled exactly like a real car dashboard, driven by your device's live GPS.

---

## ✨ Features

- 🎯 **Live GPS Speed** — reads real speed from your device GPS (m/s → km/h)
- 🧭 **Animated Needle** — smooth speedometer needle from 0 to 240 km/h
- 🔄 **Tachometer** — RPM gauge that follows your speed automatically
- ⛽ **Fuel Gauge** — animated fuel level display
- 📟 **LCD Panel** — shows ODO counter, outside temperature, gear position
- ⚠️ **Warning Lights** — Engine, Oil, Battery, TPMS icons
- 📡 **Telegram Bot** — sends your live location + speed every **5 minutes**
- 🗺️ **Google Maps Link** — every Telegram message includes a tap-to-open map link
- 💚 **Status Indicators** — GPS lock dot and Telegram send dot with live countdown

---

## 🗂️ Project Structure

```
gps-speed-dashboard/
├── server.py           # Flask backend — serves dashboard & relays to Telegram
├── index.html          # Dashboard UI — instrument cluster (HTML/CSS/Canvas)
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/gps-speed-dashboard.git
cd gps-speed-dashboard
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your Telegram Bot

| Step | Action |
|------|--------|
| 1 | Open Telegram → search **@BotFather** |
| 2 | Send `/newbot` |
| 3 | Enter a name e.g. `Speed Tracker` |
| 4 | Enter a username ending in `bot` e.g. `myspeedtracker_bot` |
| 5 | Copy the token BotFather gives you |

### 4. Get your Chat ID

| Step | Action |
|------|--------|
| 1 | Open Telegram → search **@userinfobot** |
| 2 | Press **Start** |
| 3 | Copy the number next to `Id:` |
| 4 | Also open **your own bot** and press **Start** |

### 5. Configure server.py

Open `server.py` and fill in lines 22–23:



### 6. Run the server

```bash
python server.py
```

```
╔══════════════════════════════════════════╗
║      GPS Speed Tracker  —  Backend       ║
╠══════════════════════════════════════════╣
║  Dashboard : http://localhost:5000        ║
║  Health    : http://localhost:5000/health ║
╚══════════════════════════════════════════╝
```

### 7. Open the dashboard

Navigate to **http://localhost:5000** in your browser and **allow location permission**.

> ✅ **Best experience:** Use **Chrome on Android** for real GPS speed outdoors.

---

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | `GET` | Serves the dashboard HTML |
| `/update` | `POST` | Receives GPS data from browser, relays to Telegram |
| `/health` | `GET` | Server status + Telegram config check |

### `/update` Request Body

```json
{
  "lat": 9.96694,
  "lon": 76.24033,
  "speed_kmh": 58.3,
  "accuracy": 8,
  "timestamp": 1718440200
}
```

### `/health` Response

```json
{
  "ok": true,
  "telegram_configured": true,
  "total_updates": 42,
  "last_telegram": "2026-06-15T10:30:00"
}
```

---

## 📩 Telegram Message Format

Every 5 minutes you receive:

```
🚗 Live Location Update
━━━━━━━━━━━━━━━━━━━━
📍 Coordinates:  9.96694, 76.24033
🚗 Speed:        58.3 km/h  (Normal road)
🎯 Accuracy:     ±8 m
🕐 Time:         2026-06-15 10:30:00
━━━━━━━━━━━━━━━━━━━━
🗺 Open in Google Maps
```

Plus a **separate map pin** you can tap to open navigation.

### Speed descriptions

| Speed | Icon | Label |
|-------|------|-------|
| < 5 km/h | 🅿️ | Stationary |
| 5 – 60 km/h | 🐢 | City driving |
| 60 – 110 km/h | 🚗 | Normal road |
| 110 – 140 km/h | 🛣️ | Motorway |
| > 140 km/h | ⚡ | High speed! |

---

## 🖥️ Dashboard Layout

```
┌─────────────────────────────────────────────────┐
│  ┌──────────┐   ┌──────────────┐   ┌──────────┐ │
│  │   TACHO  │   │ SPEEDOMETER  │   │   FUEL   │ │
│  │  0–8 rpm │   │  0–240 km/h  │   │   E – F  │ │
│  │          │   │              │   │          │ │
│  │ ⚙ 🛢 🔋  │   │  ┌────────┐  │   │    ⛽    │ │
│  └──────────┘   │  │  LCD   │  │   └──────────┘ │
│                 │  │ODO 499 │  │                 │
│                 │  └────────┘  │                 │
│                 └──────────────┘                 │
│  ● GPS    ● Telegram    9.96694, 76.24033        │
└─────────────────────────────────────────────────┘
```

---

## 🔧 Troubleshooting

<details>
<summary><b>Speed stays at 0</b></summary>

GPS speed (`p.coords.speed`) requires **actual movement outdoors**.
It does not work indoors or on desktop PCs.
Use a **phone browser** (Chrome on Android works best).

</details>

<details>
<summary><b>Location permission denied</b></summary>

Click the **lock icon** in your browser address bar
→ Site settings → Location → **Allow**

</details>

<details>
<summary><b>Telegram not sending</b></summary>

1. Check `BOT_TOKEN` and `CHAT_ID` are correct in `server.py`
2. Make sure you pressed **Start** on your bot in Telegram
3. Visit `http://localhost:5000/health` and check `telegram_configured: true`
4. Check the terminal window for error messages

</details>

<details>
<summary><b>Cannot reach server / CORS error</b></summary>

Make sure you open the dashboard via **http://localhost:5000**
and NOT by double-clicking `index.html` directly (which would be a `file://` URL).

</details>

<details>
<summary><b>pip install fails</b></summary>

Try:
```bash
pip install -r requirements.txt --break-system-packages
# or
python -m pip install -r requirements.txt
```

</details>

---

## 💡 Tips

- 📱 **Use Chrome on Android** outdoors for the most accurate GPS speed
- 🔋 Keep the screen on while driving so GPS stays active
- 🌐 Run the server on a **Raspberry Pi** on your home network and connect from your phone
- 👥 Use a **group Chat ID** (negative number) to share location with multiple people
- 🔒 For public deployment, add authentication and use HTTPS

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.1.1 | Web server |
| flask-cors | 5.0.1 | Allow browser cross-origin requests |
| requests | 2.32.3 | Send HTTP requests to Telegram API |

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute.

---

<div align="center">

Made with ❤️ — Built with Python, Flask, and vanilla Canvas API

</div>
