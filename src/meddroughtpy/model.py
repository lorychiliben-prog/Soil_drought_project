def update_soil_water(storage, rain, et0, capacity):
    """ Compute one day of the bounded soil-water balance.
    Args :
        storage, rain, et0, capacity: millimetres; capacity > 0.
    Return :
        (new_storage, actual_et, overflow), all in mm.
    """
    """ Compute one-day bounded bucket balance."""
    if capacity <= 0 or not 0 <= storage <= capacity:
        raise ValueError("Negative input")
    available = storage + rain
    actual_et = min(et0, available)
    remaining = available - actual_et
    new_storage = min(capacity, remaining)
    overflow = max(0, remaining - capacity)
    return new_storage, actual_et, overflow

def simulate_soil_water(weather, capacity=100.0, initial_storage=50.0):
    """ Apply the one-day update to each weather row in sequence.
    Args :
        weather: validated daily DataFrame; capacity, initial_storage: mm.
    Return :
        New DataFrame with soil_water_mm, actual_et_mm, overflow_mm, soil_fraction, dry_flag.
    """
    """ Return new DataFrame with daily soil balance."""

    if capacity <= 0 or not 0 <= initial_storage <= capacity:
        raise ValueError("Bad initial conditions")

    result = weather.copy()

    storage = float(initial_storage)

    stores, actual_ets, overflows = [], [], []

    for row in result.itertuples(index=False):
        storage, actual_et, overflow = update_soil_water(storage, row.rain_mm, row.et0_mm, capacity)

        stores.append(storage)

        actual_ets.append(actual_et)

        overflows.append(overflow)

    result["soil_water_mm"] = stores

    result["actual_et_mm"] = actual_ets

    result["overflow_mm"] = overflows

    result["soil_fraction"] = (result["soil_water_mm"] / capacity)

    result["dry_flag"] = result["soil_fraction"] < 0.30

    return result