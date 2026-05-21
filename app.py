"""
UHIS — Urban Heat Intelligence System
Flask backend for Bengaluru dashboard
"""

from flask import Flask, jsonify, render_template
from flask_cors import CORS
import random
import math
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

# ── ZONE DATA ─────────────────────────────────────────────────
ZONES = [
    {"id": 0, "name": "Whitefield",   "lat": 12.9698, "lng": 77.750, "base": 44.1, "level": "critical"},
    {"id": 1, "name": "Hebbal",       "lat": 13.0358, "lng": 77.597, "base": 42.7, "level": "critical"},
    {"id": 2, "name": "Koramangala",  "lat": 12.9352, "lng": 77.625, "base": 40.9, "level": "high"},
    {"id": 3, "name": "Marathahalli", "lat": 12.9591, "lng": 77.697, "base": 41.4, "level": "high"},
    {"id": 4, "name": "Indiranagar",  "lat": 12.9716, "lng": 77.641, "base": 39.2, "level": "moderate"},
    {"id": 5, "name": "Jayanagar",    "lat": 12.9250, "lng": 77.594, "base": 37.7, "level": "moderate"},
]

BASELINE = 34.4

ALERT_TEMPLATES = [
    {"dot": "#ff5f5f", "title": "Extreme Heat Warning",
     "desc": "Whitefield surface temp exceeds 44°C. Outdoor exposure strictly discouraged."},
    {"dot": "#ff5f5f", "title": "UHI Differential Critical",
     "desc": "+9.8°C above rural baseline across 2 zones. Peak window: 14:00–17:00."},
    {"dot": "#ff9f6b", "title": "Power Demand Surge",
     "desc": "Cooling load 330% above seasonal average. Grid stress index: elevated."},
    {"dot": "#ff9f6b", "title": "Heat Stroke Advisory",
     "desc": "WBGT index in Hebbal: 33.2°C. Medical response teams on standby."},
    {"dot": "#7fbbff", "title": "ML Model Updated",
     "desc": "Random Forest v2.4 recalibrated. 6-hour forecast confidence: 91.4%."},
]


def live_temp(zone):
    """Simulate a live temperature reading with slight jitter."""
    jitter = (random.random() - 0.5) * 1.0
    return round(zone["base"] + jitter, 1)


def uhi(temp):
    return round(temp - BASELINE, 1)


# ── ROUTES ────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/heatdata")
def heatdata():
    """
    Returns live temperature readings for all zones.
    Frontend uses this to update zone cards + map circles.
    """
    result = []
    for z in ZONES:
        t = live_temp(z)
        result.append({
            "id":    z["id"],
            "name":  z["name"],
            "lat":   z["lat"],
            "lng":   z["lng"],
            "temp":  t,
            "uhi":   uhi(t),
            "level": z["level"],
            "base":  z["base"],
        })
    return jsonify(result)


@app.route("/api/predict")
def predict():
    """
    Returns a 6-hour temperature forecast for the hottest zone (Whitefield).
    Uses a simple sine-curve model to simulate realistic diurnal patterns.
    """
    now = datetime.now()
    base_temp = live_temp(ZONES[0])  # Whitefield as reference
    forecast = []

    for h in range(6):
        # Diurnal curve: peak around hour 2–3, then drops
        curve = h * 0.7 if h <= 2 else -(h - 2) * 0.5
        noise = (random.random() - 0.5) * 0.4
        t = round(base_temp + curve + noise, 1)
        pct = min(100, ((t - 34) / 12) * 100)

        if t > 42:
            color = "linear-gradient(90deg,#ff5f5f88,#ff5f5f)"
        elif t > 40:
            color = "linear-gradient(90deg,#ff9f6b88,#ff9f6b)"
        else:
            color = "linear-gradient(90deg,#7fbbff88,#7fbbff)"

        forecast.append({
            "hour":      f"+{h}h",
            "temp":      t,
            "pct":       round(pct),
            "color":     color,
            "timestamp": (now + timedelta(hours=h)).strftime("%H:%M"),
        })

    return jsonify(forecast)


@app.route("/api/alerts")
def alerts():
    """
    Returns the live alert feed with timestamps.
    """
    now = datetime.now()
    result = []
    for i, a in enumerate(ALERT_TEMPLATES):
        t = now - timedelta(seconds=i * 380)
        result.append({
            "dot":   a["dot"],
            "title": a["title"],
            "desc":  a["desc"],
            "time":  t.strftime("%H:%M"),
        })
    return jsonify(result)


@app.route("/api/stats")
def stats():
    """
    Returns system-wide aggregate stats for the left panel.
    """
    temps = [live_temp(z) for z in ZONES]
    peak = max(temps)
    avg_uhi = round(sum(uhi(t) for t in temps) / len(temps), 1)
    humidity = random.randint(47, 55)
    wind = round(8 + random.random() * 6, 1)

    return jsonify({
        "peak_temp":   f"{peak}°C",
        "uhi_index":   f"+{uhi(peak)}°C",
        "humidity":    f"{humidity}%",
        "wind":        f"{wind} km/h",
        "at_risk_pop": "8.4 M",
        "green_cover": "18.3%",
    })


@app.route("/api/trend")
def trend():
    """
    Returns hourly temperature trend data (last 12 hours) for the sparkline chart.
    """
    base = 36.0
    data = []
    for i in range(12):
        t = round(base + math.sin(i / 1.8) * 3.5 + random.random() * 1.2, 1)
        data.append(t)
    return jsonify(data)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "system": "UHIS-BLR", "version": "1.0.0"})


# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
