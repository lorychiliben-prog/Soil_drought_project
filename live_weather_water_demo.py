"""Small live weather and river-level demo for Lorenzo's project.

Run once to save current regional weather, a recent river-level timeline,
and a simple dashboard image. Open-Meteo values are model-based current
conditions; Hub'Eau height values come from a French river gauge.
"""

from datetime import datetime, timedelta, timezone

import matplotlib.pyplot as plt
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


def make_dashboard(weather, forecast, river, latest):
    """Draw a coordinate map and timelines from the downloaded API values."""
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), constrained_layout=True)
    fig.suptitle("France live weather and river gauge demo", fontsize=16)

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
            f"{row.name} {row.temperature_c:.1f}°C\nRain {row.precipitation_mm:.1f} mm",
            (row.longitude, row.latitude),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8,
        )
    map_axis.set_title("Regional locations and current conditions")
    map_axis.set_xlabel("Longitude")
    map_axis.set_ylabel("Latitude")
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
    plt.show()


def main():
    weather = get_current_city_weather()
    forecast = get_marseille_hourly_forecast()
    latest = get_live_river_level()
    river = get_recent_river_timeline()

    print("Current city weather")
    print(weather[["name", "time", "temperature_c", "precipitation_mm"]].to_string(index=False))
    print("\nLatest river gauge reading")
    print(
        f"{latest['date_obs']} UTC | {latest['resultat_obs']:.0f} mm "
        f"({latest['water_height_m']:.3f} m)"
    )
    make_dashboard(weather, forecast, river, latest)


if __name__ == "__main__":
    main()
