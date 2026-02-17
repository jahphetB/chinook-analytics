from pathlib import Path

from db import get_connection
from queries import (
    fetch_artist_sales_rows,
    fetch_all_sales_rows,
    fetch_album_revenue_rows,
)
from services import (
    revenue_by_country,
    revenue_by_track,
    top_n_from_revenue_map,
    album_revenue_map,
)
from plots import plot_bar_from_dict


# --- Setup (runs immediately when the file is executed) ---
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DB_PATH = PROJECT_ROOT / "Chinook.db"

con = get_connection(str(DB_PATH))
cur = con.cursor()


# --- CLI Features (same behavior, now cleaner internally) ---

def get_artist_data():
    # Ask user for artist name
    Artist_name = str(input("Enter artist name?"))

    # Ask user if they want Revenue by Track or by Country
    Track_or_Country = int(
        input(
            "If you want to see Revenue of each track enter 1.\n"
            "If you want to see Revenue by Country enter 2:\n"
        )
    )

    # Query raw rows for this artist
    rows = fetch_artist_sales_rows(cur, Artist_name)

    # Compute + plot based on user choice (same output idea as before)
    if Track_or_Country == 1:
        data = revenue_by_track(rows)
        plot_bar_from_dict(
            data,
            title=f"{Artist_name}'s track sales",
            xlabel="Tacks",
            ylabel="Total sale per track",
        )
    elif Track_or_Country == 2:
        data = revenue_by_country(rows)
        plot_bar_from_dict(
            data,
            title=f"{Artist_name}'s track sales by country",
            xlabel="Country",
            ylabel="Total sale by country",
        )


def get_top_tracks():
    tops = int(input("How many top selling tracks would you like to see?\n"))

    # Fetch all sales rows (raw)
    rows = fetch_all_sales_rows(cur)

    # Compute revenue per track
    track_revenue = revenue_by_track(rows)

    # Select top N using your same repeated-max approach
    top_tracks = top_n_from_revenue_map(track_revenue, tops)

    plot_bar_from_dict(
        top_tracks,
        title=f"top {tops} selling tracks",
        xlabel="Tacks",
        ylabel="Revenue",
    )


def get_top_albums():
    tops = int(input("How many top selling albums would you like to see?\nEnter a number: "))

    # Fetch album revenue rows (raw)
    album_rows = fetch_album_revenue_rows(cur)

    # Convert to {album_title: revenue}
    album_rev = album_revenue_map(album_rows)

    # Select top N using the same repeated-max approach
    top_albums = top_n_from_revenue_map(album_rev, tops)

    plot_bar_from_dict(
        top_albums,
        title=f"Top {tops} selling albums in the Chinook database.",
        xlabel="Albums",
        ylabel="Revenues",
    )


def main():
    user_input = int(
        input(
            "What would you like to see?\n"
            "  - Sales graphs of your favorite artist? please enter 1.\n"
            "  - Top selling tracks? please enter 2.\n"
            "  - Top selling albums? please enter 3.\n"
            "Enter a number : "
        )
    )

    if user_input == 1:
        get_artist_data()
    if user_input == 2:
        get_top_tracks()
    if user_input == 3:
        get_top_albums()


if __name__ == "__main__":
    main()
