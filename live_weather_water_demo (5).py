"""Small live weather and river-level demo for Lorenzo's project.

Run once to save current regional weather, a recent river-level timeline,
and a simple dashboard image. Open-Meteo values are model-based current
conditions; Hub'Eau height values come from a French river gauge.

Install the required packages once with:
    python -m pip install pandas matplotlib requests folium
"""

from datetime import datetime, timedelta, timezone
from pathlib import Path
import time
import webbrowser
from zoneinfo import ZoneInfo

import matplotlib.pyplot as plt
import folium
from folium.plugins import HeatMap
import pandas as pd
import requests


CITIES = [
    {"name": "Paris", "latitude": 48.8566, "longitude": 2.3522},
    {"name": "Lyon", "latitude": 45.7640, "longitude": 4.8357},
    {"name": "Marseille", "latitude": 43.2965, "longitude": 5.3698},
    {"name": "Toulouse", "latitude": 43.6045, "longitude": 1.4442},
    {"name": "Nice", "latitude": 43.7102, "longitude": 7.2620},
    {"name": "Bordeaux", "latitude": 44.8378, "longitude": -0.5792},
]

RIVER_STATION = "X302001001"  # La Durance at Meyrargues (Pont Pertuis)
TIMEZONE = "Europe/Paris"
LOCAL_TZ = ZoneInfo(TIMEZONE)
REFRESH_SECONDS = 15 * 60  # refresh API data every 15 minutes
FRANCE_REGIONS_GEOJSON = (
    "https://raw.githubusercontent.com/gregoiredavid/france-geojson/"
    "master/regions-version-simplifiee.geojson"
)


def get_current_city_weather():
    """Fetch current model conditions for six French cities in one request."""
    url = "https://api.open-meteo.com/v1/forecast"
    parameters = {
        "latitude": ",".join(str(city["latitude"]) for city in CITIES),
        "longitude": ",".join(str(city["longitude"]) for city in CITIES),
        "current": (
            "temperature_2m,relative_humidity_2m,"
            "precipitation,wind_speed_10m"
        ),
        "timezone": TIMEZONE,
    }

    response = requests.get(url, params=parameters, timeout=30)
    response.raise_for_status()
    results = response.json()
    if isinstance(results, dict):
        results = [results]

    rows = []
    for city, result in zip(CITIES, results):
        current = result["current"]
        rows.append(
            {
                **city,
                "time": current["time"],
                "temperature_c": current["temperature_2m"],
                "humidity_percent": current["relative_humidity_2m"],
                "precipitation_mm": current["precipitation"],
                "wind_kmh": current["wind_speed_10m"],
            }
        )

    weather = pd.DataFrame(rows)
    weather.to_csv("france_current_weather.csv", index=False)
    return weather


def get_marseille_hourly_forecast():
    """Fetch the next 24 hourly temperature and precipitation values."""
    url = "https://api.open-meteo.com/v1/forecast"
    parameters = {
        "latitude": 43.2965,
        "longitude": 5.3698,
        "hourly": "temperature_2m,precipitation",
        "forecast_hours": 24,
        "timezone": TIMEZONE,
    }

    response = requests.get(url, params=parameters, timeout=30)
    response.raise_for_status()
    hourly = response.json()["hourly"]
    forecast = pd.DataFrame(hourly)
    forecast.to_csv("marseille_next_24_hours.csv", index=False)
    return forecast


def get_live_river_level():
    """Fetch the latest measured water height from one Hub'Eau gauge."""
    url = "https://hubeau.eaufrance.fr/api/v2/hydrometrie/observations_tr"
    parameters = {
        "code_entite": RIVER_STATION,
        "grandeur_hydro": "H",
        "size": 1,
        "sort": "desc",
    }

    response = requests.get(url, params=parameters, timeout=30)
    response.raise_for_status()
    observations = response.json()["data"]
    if not observations:
        raise RuntimeError("No recent reading was returned for the river gauge.")

    latest = observations[0]
    latest["water_height_m"] = latest["resultat_obs"] / 1000
    return latest


def get_recent_river_timeline():
    """Fetch up to 24 hours of hourly river-height observations."""
    now_utc = datetime.now(timezone.utc)
    start_utc = now_utc - timedelta(hours=24)
    url = "https://hubeau.eaufrance.fr/api/v2/hydrometrie/observations_tr"
    parameters = {
        "code_entite": RIVER_STATION,
        "grandeur_hydro": "H",
        "date_debut_obs": start_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "date_fin_obs": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "timestep": 60,
        "size": 100,
        "sort": "asc",
    }

    response = requests.get(url, params=parameters, timeout=30)
    response.raise_for_status()
    observations = response.json()["data"]
    river = pd.DataFrame(observations)
    if river.empty:
        raise RuntimeError("No recent river timeline was returned.")

    river["time_local"] = pd.to_datetime(river["date_obs"], utc=True).dt.tz_convert(TIMEZONE)
    river["water_height_m"] = river["resultat_obs"] / 1000
    river = river.sort_values("time_local")
    river.to_csv("durance_recent_water_level.csv", index=False)
    return river


def download_historical_weather(start_date="1988-01-01", end_date="2024-12-31"):
    """Download daily Marseille history for the longer drought project."""
    url = "https://archive-api.open-meteo.com/v1/archive"
    parameters = {
        "latitude": 43.2965,
        "longitude": 5.3698,
        "start_date": start_date,
        "end_date": end_date,
        "daily": (
            "temperature_2m_max,temperature_2m_min,temperature_2m_mean,"
            "precipitation_sum,et0_fao_evapotranspiration"
        ),
        "timezone": TIMEZONE,
    }

    response = requests.get(url, params=parameters, timeout=60)
    response.raise_for_status()
    history = pd.DataFrame(response.json()["daily"])
    history.to_csv("marseille_weather_history.csv", index=False)
    return history


def make_interactive_weather_map(weather):
    """Save a real map with live city markers and toggleable weather heat layers."""
    fetched_at = datetime.now(LOCAL_TZ).strftime("%d %b %Y, %H:%M:%S %Z")
    geo_map = folium.Map(
        location=[46.5, 2.8],
        zoom_start=5,
        tiles=None,
        control_scale=True,
    )

    # Draw regional boundaries directly from GeoJSON instead of loading raster
    # map tiles. This avoids blocked tile servers and still gives a geographic
    # basemap beneath the weather layers.
    try:
        boundary_response = requests.get(FRANCE_REGIONS_GEOJSON, timeout=30)
        boundary_response.raise_for_status()
        folium.GeoJson(
            boundary_response.json(),
            name="French regional boundaries",
            style_function=lambda feature: {
                "fillColor": "#e8eef4",
                "color": "#64748b",
                "weight": 1.5,
                "fillOpacity": 0.9,
            },
        ).add_to(geo_map)
    except (requests.RequestException, ValueError, KeyError):
        folium.Marker(
            location=[46.5, 2.8],
            icon=folium.DivIcon(
                html='<div style="font:14px Arial;background:white;padding:6px;">'
                "Regional outline unavailable; city locations and heat layers remain."
                "</div>"
            ),
        ).add_to(geo_map)

    # Keep measured city values visible over either smoothed heat layer.
    for row in weather.itertuples():
        popup = (
            f"<b>{row.name}</b><br>"
            f"Temperature: {row.temperature_c:.1f} °C<br>"
            f"Rain: {row.precipitation_mm:.1f} mm<br>"
            f"Wind: {row.wind_kmh:.1f} km/h<br>"
            f"Weather time: {row.time} (Europe/Paris)"
        )
        folium.CircleMarker(
            location=[row.latitude, row.longitude],
            radius=7,
            color="#172554",
            weight=1,
            fill=True,
            fill_color="#ffffff",
            fill_opacity=1,
            tooltip=f"{row.name}: {row.temperature_c:.1f} °C",
            popup=folium.Popup(popup, max_width=260),
        ).add_to(geo_map)

    temp_values = weather["temperature_c"].astype(float)
    temp_min, temp_max = temp_values.min(), temp_values.max()
    if temp_max == temp_min:
        temp_weights = [0.5] * len(weather)
    else:
        temp_weights = ((temp_values - temp_min) / (temp_max - temp_min)).tolist()

    temperature_layer = folium.FeatureGroup(name="Temperature heat map", show=True)
    HeatMap(
        [
            [row.latitude, row.longitude, weight]
            for row, weight in zip(weather.itertuples(), temp_weights)
        ],
        radius=48,
        blur=35,
        min_opacity=0.25,
        gradient={0.0: "#2563eb", 0.5: "#facc15", 1.0: "#dc2626"},
    ).add_to(temperature_layer)
    temperature_layer.add_to(geo_map)

    rain_values = weather["precipitation_mm"].astype(float).clip(lower=0)
    rain_max = rain_values.max()
    rain_weights = (rain_values / rain_max).tolist() if rain_max > 0 else [0.0] * len(weather)
    rain_layer = folium.FeatureGroup(name="Rain heat map", show=False)
    if rain_max > 0:
        HeatMap(
            [
                [row.latitude, row.longitude, weight]
                for row, weight in zip(weather.itertuples(), rain_weights)
            ],
            radius=48,
            blur=35,
            min_opacity=0.25,
            gradient={0.0: "#bfdbfe", 0.5: "#2563eb", 1.0: "#172554"},
        ).add_to(rain_layer)
    else:
        folium.Marker(
            location=[46.5, 2.8],
            icon=folium.DivIcon(
                html='<div style="font-size:14px;background:white;padding:6px;">'
                "No rain reported at the six sampled cities in this snapshot.</div>"
            ),
        ).add_to(rain_layer)
    rain_layer.add_to(geo_map)

    folium.LayerControl(collapsed=False).add_to(geo_map)
    note = (
        '<div style="position:fixed;top:10px;left:50px;z-index:9999;'
        'background:white;padding:8px 12px;border:1px solid #64748b;'
        'border-radius:4px;font:14px Arial;">'
        f"<b>Live French weather</b> · fetched {fetched_at}<br>"
        "Heat layers are smoothed from six city readings; markers show the API values.<br>"
        "Regional outline: IGN/Admin Express GeoJSON via france-geojson."
        "</div>"
    )
    geo_map.get_root().html.add_child(folium.Element(note))
    # The Python loop rewrites this file every 15 minutes. Reloading the page
    # makes the browser display the newly fetched map without opening new tabs.
    geo_map.get_root().header.add_child(
        folium.Element('<meta http-equiv="refresh" content="600">')
    )
    geo_map.save("live_weather_geomap.html")
    return "live_weather_geomap.html"


def make_dashboard(weather, forecast, river, latest):
    """Draw a live geo map and timelines from the downloaded API values."""
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), constrained_layout=True)
    snapshot_time = datetime.now(LOCAL_TZ).strftime("%d %b %Y, %H:%M:%S %Z")
    fig.suptitle(
        f"France live weather and river gauge demo\nFetched: {snapshot_time}",
        fontsize=15,
    )

    map_axis, forecast_axis, river_axis = axes
    points = map_axis.scatter(
        weather["longitude"],
        weather["latitude"],
        c=weather["temperature_c"],
        cmap="coolwarm",
        s=180,
        edgecolors="#1f2937",
        linewidths=1,
    )
    for row in weather.itertuples():
        map_axis.annotate(
            f"{row.name}\n{row.temperature_c:.1f} °C | rain {row.precipitation_mm:.1f} mm",
            (row.longitude, row.latitude),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8,
        )
    map_axis.set_title("Live conditions by location\n(colour = temperature)", fontsize=11)
    map_axis.set_xlabel("Longitude (°E)")
    map_axis.set_ylabel("Latitude (°N)")
    map_axis.set_xlim(-1.5, 8.5)
    map_axis.set_ylim(42.5, 51.5)
    map_axis.grid(alpha=0.2)
    fig.colorbar(points, ax=map_axis, label="Temperature (°C)")

    times = pd.to_datetime(forecast["time"])
    forecast_axis.plot(times, forecast["temperature_2m"], color="#d24c35", marker="o")
    forecast_axis.set_title("Marseille: next 24 hours")
    forecast_axis.set_ylabel("Temperature (°C)")
    forecast_axis.tick_params(axis="x", rotation=45)
    forecast_axis.grid(alpha=0.25)
    rain_axis = forecast_axis.twinx()
    rain_axis.bar(times, forecast["precipitation"], color="#2878b5", alpha=0.28, width=0.025)
    rain_axis.set_ylabel("Hourly precipitation (mm)", color="#2878b5")

    river_axis.plot(
        river["time_local"],
        river["water_height_m"],
        color="#2878b5",
        marker="o",
        markersize=3,
    )
    river_axis.set_title("Durance gauge: recent measured height")
    river_axis.set_ylabel("Water height (m)")
    river_axis.tick_params(axis="x", rotation=45)
    river_axis.grid(alpha=0.25)
    river_axis.text(
        0.03,
        0.97,
        f"Latest: {latest['water_height_m']:.3f} m",
        transform=river_axis.transAxes,
        va="top",
        fontsize=10,
        bbox={"facecolor": "white", "edgecolor": "#cbd5e1", "alpha": 0.9},
    )

    fig.savefig("live_weather_water_dashboard.png", dpi=160)
    plt.close(fig)


def main():
    map_path = Path("live_weather_geomap.html").resolve()
    first_update = True
    print("Live weather map is running. Press Ctrl+C to stop.")

    while True:
        try:
            weather = get_current_city_weather()
            forecast = get_marseille_hourly_forecast()
            latest = get_live_river_level()
            river = get_recent_river_timeline()
            map_file = make_interactive_weather_map(weather)
            make_dashboard(weather, forecast, river, latest)

            fetched_at = datetime.now(LOCAL_TZ).strftime("%d %b %Y, %H:%M:%S %Z")
            print(f"\nSnapshot fetched: {fetched_at}")
            print(weather[["name", "time", "temperature_c", "precipitation_mm"]].to_string(index=False))
            print(
                f"\nLatest Durance gauge: {latest['resultat_obs']:.0f} mm "
                f"({latest['water_height_m']:.3f} m), {latest['date_obs']} UTC"
            )
            print(f"\nInteractive map: {map_path}")
            print("Timeline figure refreshed: live_weather_water_dashboard.png")

            if first_update:
                webbrowser.open(map_path.as_uri())
                first_update = False
        except requests.RequestException as error:
            print(f"API request failed: {error}")
            print("Keeping the last successful map. Will retry after 15 minutes.")
        except (KeyError, ValueError, RuntimeError) as error:
            print(f"Could not build this snapshot: {error}")
            print("Keeping the last successful map. Will retry after 15 minutes.")

        time.sleep(REFRESH_SECONDS)


if __name__ == "__main__":
    main()
