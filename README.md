# UHIS — Urban Heat Intelligence System · Bengaluru

Real-time urban heat island monitoring dashboard with a Flask backend.

## Project structure

```
uhis-dashboard/
├── app.py               ← Flask backend (API + serves the page)
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── templates/
    └── index.html       ← Frontend (your original design, API-wired)
```

## API endpoints

| Endpoint       | Returns                                      |
|----------------|----------------------------------------------|
| `GET /`        | The dashboard HTML                           |
| `GET /api/heatdata` | Live temp + level for all 6 zones       |
| `GET /api/predict`  | 6-hour forecast for Whitefield          |
| `GET /api/alerts`   | Alert feed with timestamps              |
| `GET /api/stats`    | System-wide aggregate stats             |
| `GET /api/trend`    | Hourly trend data (last 12 hrs)         |
| `GET /health`       | Health check                            |

---

## Option A — Run with Docker (recommended)

```bash
# 1. Build and start
docker compose up --build

# 2. Open your browser
open http://localhost:5000
```

To stop:
```bash
docker compose down
```

---

## Option B — Run locally (no Docker)

```bash
# 1. Create a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the dev server
python app.py

# 4. Open your browser
open http://localhost:5000
```

---

## Submitting to GitHub

```bash
# From the uhis-dashboard/ folder:
git init
git add .
git commit -m "initial commit: UHIS dashboard + Flask backend"

# Create a repo on github.com, then:
git remote add origin https://github.com/YOUR_USERNAME/uhis-dashboard.git
git branch -M main
git push -u origin main
```

> **Tip:** Add a `.gitignore` to avoid committing venv and cache files — a Python `.gitignore` template from github.com/github/gitignore works perfectly.
