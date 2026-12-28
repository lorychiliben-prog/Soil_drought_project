from meddroughtpy.io_data import load_weather
from meddroughtpy.project import run_parcel_simulation

w = load_weather("data/raw/marseille_weather.csv")
r = run_parcel_simulation(w, 100, 50)
print(r["dry_days"])
print(len(r["daily"]))
print(len(r["monthly"]))