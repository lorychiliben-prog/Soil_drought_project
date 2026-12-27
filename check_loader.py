from meddroughtpy.io_data import load_weather

w = load_weather(
    "data/raw/marseille_weather.csv"
)
print(len(w))
print(w["date"].iloc[0].date())
print(w["rain_mm"].head(3).tolist())