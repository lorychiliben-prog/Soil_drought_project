from pathlib import Path
from io_data import load_weather
from model import simulate_soil_water
from analysis import summarize_monthly, count_dry_days
from plots import plot_weather_and_storage

def main():
    """ Coordinate data loading, simulation, analysis and outputs.
    Args :
        No parameters.
    Return :
        None; saves outputs/simulated_daily.csv and simulation.png.
    """
    """ Run complete drought teaching pipeline."""
    base = Path(__file__).resolve().parent
    source = base / "data" / "marseille_weather.csv"
    weather = load_weather(source)
    result = simulate_soil_water(weather, 100, 50)
    print("Dry days:", count_dry_days(result))
    print(summarize_monthly(result).head())
    output = base / "outputs"
    output.mkdir(exist_ok=True)
    result.to_csv(output / "simulated_daily.csv", index=False)
    plot_weather_and_storage(result, output / "simulation.png", 100)
    print("Saved outputs")
    raise NotImplementedError