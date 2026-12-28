from .analysis import count_dry_days, summarize_monthly
from .model import simulate_soil_water

def run_parcel_simulation(weather, capacity=100.0, initial_storage=50.0):
    """ Run the shared parcel model and return data for its callers.

        Arguments :
            weather: Validated daily weather DataFrame.
            capacity, initial_storage: Soil-water depths in mm.
        Returns :
            Dictionary with daily, monthly, dry_days and parameters.
        Raises :
            ValueError: Invalid model parameters or water inputs.
        
        Callers handle display, HTTP serialization and file writing.
    """

    daily = simulate_soil_water(weather, capacity, initial_storage)
    return {
        "daily": daily,
        "monthly": summarize_monthly(daily),
        "dry_days": count_dry_days(daily),
        "parameters": {
            "capacity_mm": capacity,
            "initial_storage_mm": initial_storage,
            "dry_threshold_fraction": 0.30,
        },
    }