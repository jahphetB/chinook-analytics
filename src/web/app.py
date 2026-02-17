from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles


# Reuse your existing layers
from src.db import get_connection
from src.queries import (
    fetch_all_sales_rows,
    fetch_album_revenue_rows,
    fetch_artist_sales_rows,
    fetch_artists,
    fetch_albums_for_artist,
    fetch_tracks_for_album,
    fetch_track_revenue_by_country,
)
from src.services import (
    revenue_by_track,
    revenue_by_country,
    top_n_from_revenue_map,
    album_revenue_map,
)

app = FastAPI(
    title="Chinook Analytics API",
    version="1.0.0",
)

WEB_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = WEB_DIR / "templates"
STATIC_DIR = WEB_DIR / "static"

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    return (TEMPLATES_DIR / "index.html").read_text(encoding="utf-8")


# Reliable DB path (same logic as main.py)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_ROOT / "Chinook.db"


def get_cur():
    """Create a short-lived DB cursor for each request."""
    con = get_connection(str(DB_PATH))
    return con, con.cursor()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/top/tracks")
def top_tracks(n: int = Query(10, ge=1, le=50)):
    con, cur = get_cur()
    try:
        rows = fetch_all_sales_rows(cur)
        rev_map = revenue_by_track(rows)
        top = top_n_from_revenue_map(rev_map, n)
        return {"n": n, "items": top}
    finally:
        con.close()


@app.get("/top/albums")
def top_albums(n: int = Query(10, ge=1, le=50)):
    con, cur = get_cur()
    try:
        album_rows = fetch_album_revenue_rows(cur)
        rev_map = album_revenue_map(album_rows)
        top = top_n_from_revenue_map(rev_map, n)
        return {"n": n, "items": top}
    finally:
        con.close()


@app.get("/artist/{artist_name}/tracks")
def artist_by_track(artist_name: str):
    con, cur = get_cur()
    try:
        rows = fetch_artist_sales_rows(cur, artist_name)
        data = revenue_by_track(rows)
        return {"artist": artist_name, "items": data}
    finally:
        con.close()


@app.get("/artist/{artist_name}/countries")
def artist_by_country(artist_name: str):
    con, cur = get_cur()
    try:
        rows = fetch_artist_sales_rows(cur, artist_name)
        data = revenue_by_country(rows)
        return {"artist": artist_name, "items": data}
    finally:
        con.close()

@app.get("/track/{track_id}/revenue")
def track_revenue(track_id: int):
    con, cur = get_cur()
    try:
        rows = fetch_track_revenue_by_country(cur, track_id)
        by_country = {country: rev for (country, rev) in rows}
        total = sum(by_country.values())
        return {"track_id": track_id, "total_revenue": total, "by_country": by_country}
    finally:
        con.close()


@app.get("/catalog/artists")
def catalog_artists():
    con, cur = get_cur()
    try:
        rows = fetch_artists(cur)
        # Return as list of objects for frontend convenience
        items = [{"id": a_id, "name": name} for (a_id, name) in rows]
        return {"items": items}
    finally:
        con.close()


@app.get("/catalog/artists/{artist_id}/albums")
def catalog_albums(artist_id: int):
    con, cur = get_cur()
    try:
        rows = fetch_albums_for_artist(cur, artist_id)
        items = [{"id": alb_id, "title": title, "track_count": track_count} for (alb_id, title, track_count) in rows]
        return {"artist_id": artist_id, "items": items}
    finally:
        con.close()


@app.get("/catalog/albums/{album_id}/tracks")
def catalog_tracks(album_id: int):
    con, cur = get_cur()
    try:
        rows = fetch_tracks_for_album(cur, album_id)
        items = [{"id": t_id, "name": name} for (t_id, name) in rows]
        return {"album_id": album_id, "items": items}
    finally:
        con.close()



