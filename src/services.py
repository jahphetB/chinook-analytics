def revenue_by_country(rows):
    """
    rows format:
    (track_name, quantity, unit_price, billing_country)

    returns:
    {country: total_revenue}
    """
    revenue = {}
    for track, quantity, unit_price, country in rows:
        revenue[country] = revenue.get(country, 0) + (quantity * unit_price)
    return revenue


def revenue_by_track(rows):
    """
    rows format:
    (track_name, quantity, unit_price, billing_country)

    returns:
    {track_name: total_revenue}
    """
    revenue = {}
    for track, quantity, unit_price, country in rows:
        revenue[track] = revenue.get(track, 0) + (quantity * unit_price)
    return revenue


def top_n_from_revenue_map(revenue_map, n):
    """
    repeatedly pick max, move it into a new dict, remove from original.

    returns:
    {name: revenue} for top N items (in selection order)
    """
    # Make a copy so we don't mutate the original dict
    working = dict(revenue_map)

    top = {}
    for _ in range(n):
        if not working:
            break

        max_value = max(working.values())
        max_key = ""

        # find the key that has the max revenue
        for k, v in working.items():
            if v == max_value:
                max_key = k
                break

        top[max_key] = max_value
        working.pop(max_key)

    return top


def album_revenue_map(album_rows):
    """
    album_rows format:
    (artist_name, album_id, album_title, revenue)

    returns:
    {album_title: revenue}
    """
    revenue = {}
    for artist_name, album_id, title, rev in album_rows:
        revenue[title] = revenue.get(title, 0) + rev
    return revenue
