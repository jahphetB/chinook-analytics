def fetch_artist_sales_rows(cur, artist_name: str):
    """
    Returns rows for a single artist:
    (Track.Name, InvoiceLine.Quantity, InvoiceLine.UnitPrice, Invoice.BillingCountry)
    """
    sql = """
    select Track.Name, InvoiceLine.Quantity, InvoiceLine.UnitPrice, Invoice.BillingCountry
    from Artist
    join Album on Artist.ArtistID = Album.ArtistID
    join Track on Album.AlbumID = Track.AlbumID
    join InvoiceLine on Track.TrackID = InvoiceLine.TrackID
    join Invoice on InvoiceLine.InvoiceID = Invoice.InvoiceID
    where Artist.Name = ?
    """
    cur.execute(sql, (artist_name,))
    return cur.fetchall()


def fetch_all_sales_rows(cur):
    """
    Returns rows for all tracks:
    (Track.Name, InvoiceLine.Quantity, InvoiceLine.UnitPrice, Invoice.BillingCountry)
    """
    sql = """
    select Track.Name, InvoiceLine.Quantity, InvoiceLine.UnitPrice, Invoice.BillingCountry
    from Artist
    join Album on Artist.ArtistID = Album.ArtistID
    join Track on Album.AlbumID = Track.AlbumID
    join InvoiceLine on Track.TrackID = InvoiceLine.TrackID
    join Invoice on InvoiceLine.InvoiceID = Invoice.InvoiceID
    """
    cur.execute(sql)
    return cur.fetchall()


def fetch_album_revenue_rows(cur):
    """
    Returns album revenue rows:
    (Artist.Name, Album.AlbumID, Album.Title, revenue)
    """
    sql = """
    select Artist.Name,
           Album.AlbumID,
           Album.Title,
           sum(InvoiceLine.Quantity * InvoiceLine.UnitPrice)
    from Artist
    join Album on Artist.ArtistID = Album.ArtistID
    join Track on Album.AlbumID = Track.AlbumID
    join InvoiceLine on Track.TrackID = InvoiceLine.TrackID
    join Invoice on InvoiceLine.InvoiceID = Invoice.InvoiceID
    group by Album.Title
    """
    cur.execute(sql)
    return cur.fetchall()

def fetch_artists(cur):
    """
    Returns: [(ArtistId, Name), ...] ordered by name
    """
    sql = """
    select ArtistId, Name
    from Artist
    order by Name
    """
    cur.execute(sql)
    return cur.fetchall()


def fetch_albums_for_artist(cur, artist_id: int):
    """
    Returns: [(AlbumId, Title, TrackCount), ...] for one artist ordered by title
    """
    sql = """
    select
      Album.AlbumId,
      Album.Title,
      count(Track.TrackId) as TrackCount
    from Album
    left join Track on Track.AlbumId = Album.AlbumId
    where Album.ArtistId = ?
    group by Album.AlbumId, Album.Title
    order by Album.Title
    """
    cur.execute(sql, (artist_id,))
    return cur.fetchall()


def fetch_tracks_for_album(cur, album_id: int):
    """
    Returns: [(TrackId, Name), ...] for one album ordered by track number (if available) then name
    """
    sql = """
    select TrackId, Name
    from Track
    where AlbumId = ?
    order by TrackId
    """
    cur.execute(sql, (album_id,))
    return cur.fetchall()

def fetch_track_revenue_by_country(cur, track_id: int):
    """
    Returns: [(BillingCountry, Revenue), ...] for a track
    Revenue = sum(quantity * unitprice)
    """
    sql = """
    select
      Invoice.BillingCountry,
      sum(InvoiceLine.Quantity * InvoiceLine.UnitPrice) as Revenue
    from InvoiceLine
    join Invoice on Invoice.InvoiceId = InvoiceLine.InvoiceId
    where InvoiceLine.TrackId = ?
    group by Invoice.BillingCountry
    order by Revenue desc
    """
    cur.execute(sql, (track_id,))
    return cur.fetchall()


