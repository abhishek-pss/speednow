<div align="center">

# 🚗 SpeedNow

### Real-time GPS Speed Dashboard with Live Telegram Tracking

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.1-000000?style=for-the-badge&logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![Issues](https://img.shields.io/github/issues/abhishek-pss/speednow?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A browser-based GPS speedometer that turns your phone into a real-time vehicle dashboard with Telegram location tracking.

</div>

---

## 📸 Preview

SpeedNow transforms your phone into a modern digital vehicle dashboard using live GPS data.

### Features Included

- 🚗 Real-time Speedometer
- 🔄 Tachometer (RPM Gauge)
- ⛽ Fuel Gauge
- 📟 LCD Information Display
- ⚠️ Warning Indicators
- 📡 GPS Tracking
- 📩 Telegram Updates
- 🗺️ Google Maps Links

---

## ✨ Features

- 🎯 Live GPS speed tracking
- 🚗 Animated speedometer (0–240 km/h)
- 🔄 Dynamic RPM simulation
- ⛽ Fuel level gauge
- 📟 LCD dashboard display
- ⚠️ Engine, oil, battery and TPMS indicators
- 📡 Telegram location updates
- 🗺️ Direct Google Maps links
- 📱 Mobile-friendly design
- 🌙 Modern dark dashboard theme

---

## 🗂️ Project Structure

```text
speednow/
├── server.py
├── index.html
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/abhishek-pss/speednow.git
cd speednow
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Telegram

Open `server.py` and update:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"
```

### 4. Run Server

```bash
python server.py
```

Expected output:

```text
╔══════════════════════════════════════════╗
║         SpeedNow Backend Running         ║
╠══════════════════════════════════════════╣
║ Dashboard : http://localhost:5000        ║
║ Health    : http://localhost:5000/health ║
╚══════════════════════════════════════════╝
```

---

## 🌐 Usage

Open:

```text
http://localhost:5000
```

Allow location permission when prompted.

### Best Experience

- Chrome on Android
- Outdoor GPS signal
- High Accuracy Location enabled

---

## 📡 API Endpoints

| Endpoint | Method | Description |
|-----------|----------|-------------|
| `/` | GET | Dashboard UI |
| `/update` | POST | GPS updates |
| `/health` | GET | Health status |

### Example GPS Update

```json
{
  "lat": 9.96694,
  "lon": 76.24033,
  "speed_kmh": 58.3,
  "accuracy": 8,
  "timestamp": 1718440200
}
```

### Example Health Response

```json
{
  "ok": true,
  "telegram_configured": true,
  "total_updates": 42
}
```

---

## 📩 Telegram Notifications

Example notification:

```text
🚗 Live Location Update
━━━━━━━━━━━━━━━━━━━━

📍 Coordinates: 9.96694, 76.24033
🚗 Speed: 58.3 km/h
🎯 Accuracy: ±8 m
🕐 Time: 2026-06-15 10:30:00

━━━━━━━━━━━━━━━━━━━━

🗺 Open in Google Maps
```

---

## 🚦 Speed Categories

| Speed | Status |
|---------|---------|
| < 5 km/h | 🅿️ Stationary |
| 5 – 60 km/h | 🐢 City Driving |
| 60 – 110 km/h | 🚗 Normal Road |
| 110 – 140 km/h | 🛣️ Highway |
| > 140 km/h | ⚡ High Speed |

---

## 🖥️ Dashboard Layout

```text
┌─────────────────────────────────────────┐
│ TACHO      SPEEDOMETER      FUEL         │
│ RPM        0–240 km/h       E – F        │
│                                         │
│           LCD DISPLAY                   │
│         ODO • TEMP • GEAR               │
│                                         │
│ GPS ●      TELEGRAM ●                   │
└─────────────────────────────────────────┘
```

---

## 🔧 Troubleshooting

### Speed Shows 0 km/h

GPS speed requires actual movement.

- Test outdoors
- Enable GPS
- Use a smartphone
- Allow location access

### Location Permission Denied

Allow location permission in browser settings.

### Telegram Not Sending

Check:

1. BOT_TOKEN is correct
2. CHAT_ID is correct
3. Bot has been started
4. `/health` endpoint reports success

### Cannot Connect to Server

Use:

```text
http://localhost:5000
```

Do not open `index.html` directly.

### Dependency Errors

Try:

```bash
python -m pip install -r requirements.txt
```

---

## 💡 Tips

- Use Android Chrome for best GPS accuracy
- Keep screen active while tracking
- Run on Raspberry Pi for 24/7 tracking
- Use Telegram groups for shared tracking
- Add HTTPS before public deployment

---

## 📦 Dependencies

| Package | Purpose |
|----------|---------|
| Flask | Web server |
| flask-cors | Cross-origin support |
| requests | Telegram API |

---

## 🐞 Report Issues

Found a bug or have an idea?

- Issues: https://github.com/abhishek-pss/speednow/issues

---

## ⭐ Support the Project

If you like SpeedNow:

- ⭐ Star the repository
- 🐞 Report bugs
- 💡 Suggest features
- 🔄 Share with others

Repository:

https://github.com/abhishek-pss/speednow

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

Made with ❤️ using Python, Flask, JavaScript and GPS Technology

### SpeedNow

</div>
