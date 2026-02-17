let tracksChart, albumsChart, artistChart;
let trackRevenueChart;


function toChartData(itemsObj) {
  const labels = Object.keys(itemsObj);
  const values = Object.values(itemsObj);
  return { labels, values };
}

function renderBarChart(canvasId, title, itemsObj, existingChart) {
  const { labels, values } = toChartData(itemsObj);
  const ctx = document.getElementById(canvasId);

  if (existingChart) {
    existingChart.destroy();
  }

  return new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: title,
          data: values,
        },
      ],
    },
    options: {
      responsive: true,
      plugins: {
        legend: { display: true },
      },
      scales: {
        x: { ticks: { autoSkip: true, maxRotation: 60, minRotation: 0 } },
        y: { beginAtZero: true },
      },
    },
  });
}

async function loadTrackRevenue(trackId) {
  const text = document.getElementById("trackRevenueText");

  if (!trackId) {
    text.textContent = "Select a track to see revenue.";
    if (trackRevenueChart) trackRevenueChart.destroy();
    return;
  }

  const res = await fetch(`/track/${trackId}/revenue`);
  const data = await res.json();

  text.textContent = `Total revenue: $${data.total_revenue.toFixed(2)} (by country below)`;

  trackRevenueChart = renderBarChart(
    "trackRevenueChart",
    "Revenue by Country",
    data.by_country,
    trackRevenueChart
  );
}


async function loadTopTracks() {
  const n = document.getElementById("tracksN").value;
  const res = await fetch(`/top/tracks?n=${n}`);
  const data = await res.json();
  tracksChart = renderBarChart("tracksChart", `Top ${data.n} Tracks`, data.items, tracksChart);
}

async function loadTopAlbums() {
  const n = document.getElementById("albumsN").value;
  const res = await fetch(`/top/albums?n=${n}`);
  const data = await res.json();
  albumsChart = renderBarChart("albumsChart", `Top ${data.n} Albums`, data.items, albumsChart);
}

async function loadArtist(kind) {
  const name = document.getElementById("artistName").value.trim();
  if (!name) {
    alert("Type an artist name first (e.g., AC/DC)");
    return;
  }

  const endpoint =
    kind === "tracks"
      ? `/artist/${encodeURIComponent(name)}/tracks`
      : `/artist/${encodeURIComponent(name)}/countries`;

  const res = await fetch(endpoint);
  const data = await res.json();

  const title =
    kind === "tracks"
      ? `${data.artist} Revenue by Track`
      : `${data.artist} Revenue by Country`;

  artistChart = renderBarChart("artistChart", title, data.items, artistChart);
}

document.getElementById("loadTracks").addEventListener("click", loadTopTracks);
document.getElementById("loadAlbums").addEventListener("click", loadTopAlbums);
document.getElementById("artistTracks").addEventListener("click", () => loadArtist("tracks"));
document.getElementById("artistCountries").addEventListener("click", () => loadArtist("countries"));

// Load default charts on first open
loadTopTracks();
loadTopAlbums();

async function loadArtists() {
  const artistSelect = document.getElementById("artistSelect");
  const albumSelect = document.getElementById("albumSelect");
  const trackSelect = document.getElementById("trackSelect");

  // Reset
  artistSelect.innerHTML = "";
  albumSelect.innerHTML = "";
  trackSelect.innerHTML = "";
  albumSelect.disabled = true;
  trackSelect.disabled = true;

  const res = await fetch("/catalog/artists");
  const data = await res.json();

  // placeholder
  const ph = document.createElement("option");
  ph.value = "";
  ph.textContent = "— Select an artist —";
  artistSelect.appendChild(ph);

  for (const a of data.items) {
    const opt = document.createElement("option");
    opt.value = a.id;
    opt.textContent = a.name;
    artistSelect.appendChild(opt);
  }
}

let allArtists = [];

function renderArtistOptions(filterText = "") {
  const artistSelect = document.getElementById("artistSelect");
  const albumSelect = document.getElementById("albumSelect");
  const trackSelect = document.getElementById("trackSelect");

  artistSelect.innerHTML = "";

  const ph = document.createElement("option");
  ph.value = "";
  ph.textContent = "— Select an artist —";
  artistSelect.appendChild(ph);

  const f = filterText.trim().toLowerCase();

  for (const a of allArtists) {
    if (f && !a.name.toLowerCase().includes(f)) continue;
    const opt = document.createElement("option");
    opt.value = a.id;
    opt.textContent = a.name;
    artistSelect.appendChild(opt);
  }

  // reset dependent dropdowns
  albumSelect.innerHTML = "";
  trackSelect.innerHTML = "";
  albumSelect.disabled = true;
  trackSelect.disabled = true;
}

async function loadArtists() {
  const res = await fetch("/catalog/artists");
  const data = await res.json();
  allArtists = data.items;
  renderArtistOptions("");
}

document.getElementById("artistSearch").addEventListener("input", (e) => {
  renderArtistOptions(e.target.value);
});

async function loadAlbumsForArtist(artistId) {
  const albumSelect = document.getElementById("albumSelect");
  const trackSelect = document.getElementById("trackSelect");

  albumSelect.innerHTML = "";
  trackSelect.innerHTML = "";
  trackSelect.disabled = true;

  if (!artistId) {
    albumSelect.disabled = true;
    return;
  }

  const res = await fetch(`/catalog/artists/${artistId}/albums`);
  const data = await res.json();

  const ph = document.createElement("option");
  ph.value = "";
  ph.textContent = "— Select an album —";
  albumSelect.appendChild(ph);
  
  for (const alb of data.items) {
    const opt = document.createElement("option");
    opt.value = alb.id;
    opt.textContent = `${alb.title} (${alb.track_count} tracks)`;
    albumSelect.appendChild(opt);}


  albumSelect.disabled = false;
}

async function loadTracksForAlbum(albumId) {
  const trackSelect = document.getElementById("trackSelect");
  trackSelect.innerHTML = "";

  if (!albumId) {
    trackSelect.disabled = true;
    return;
  }

  const res = await fetch(`/catalog/albums/${albumId}/tracks`);
  const data = await res.json();

  const ph = document.createElement("option");
  ph.value = "";
  ph.textContent = `— ${data.items.length} tracks —`;
  trackSelect.appendChild(ph);

  for (const t of data.items) {
    const opt = document.createElement("option");
    opt.value = t.id;
    opt.textContent = t.name;
    trackSelect.appendChild(opt);
  }

  trackSelect.disabled = false;
}

// Hook up events
document.getElementById("artistSelect").addEventListener("change", (e) => {
  loadAlbumsForArtist(e.target.value);
});

document.getElementById("albumSelect").addEventListener("change", (e) => {
  loadTracksForAlbum(e.target.value);
});

document.getElementById("trackSelect").addEventListener("change", (e) => {
  loadTrackRevenue(e.target.value);
});


// Load catalog on page open
loadArtists();

