# Chinook Analytics Web App

An interactive analytics dashboard built on the Chinook SQLite database using FastAPI (backend) and Chart.js (frontend).

This project demonstrates clean backend architecture, API design, and full-stack integration.

---

## Features

- Top N tracks by revenue
- Top N albums by revenue
- Artist revenue by track
- Artist revenue by country
- Interactive catalog browser (Artist → Album → Tracks)
- Track-level revenue breakdown by country

Revenue formula:
InvoiceLine.Quantity × InvoiceLine.UnitPrice

---

## Tech Stack

Backend:
- Python
- FastAPI
- SQLite

Frontend:
- HTML
- CSS
- Vanilla JavaScript
- Chart.js

---

## Architecture

Layered structure with separation of concerns:

- `queries.py` → raw SQL (data access layer)
- `services.py` → business logic (aggregation, top-N)
- `app.py` → API endpoints (web layer)
- `static/` → frontend JavaScript and styling
- `templates/` → HTML views

This structure makes the system:
- Easy to extend
- Testable
- Web-ready
- Replaceable (SQLite → PostgreSQL, CLI → Web)

---

## How to Run Locally

### 1. Create and activate virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Run the server

```powershell
python -m uvicorn src.web.app:app --reload
```

Open:

```
http://127.0.0.1:8000/
```

API docs available at:

```
http://127.0.0.1:8000/docs
```

---

## Future Improvements

- Deploy to cloud (Render / Railway / Azure)
- Add authentication
- Replace SQLite with PostgreSQL
- Add caching layer
- Convert frontend to React
- Add pagination & sorting controls
- Add revenue trend over time (time-series charts)

---

