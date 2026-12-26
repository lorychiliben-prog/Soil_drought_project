from math import isfinite

def update_soil_water(storage, rain, et0, capacity):
    """ Calculate one day of the bounded soil-water balance.
    Args :
        storage, rain, et0, capacity: Water depths in mm for one day.
        Require finite values, capacity > 0 and 0 <= storage <= capacity.
        Rain and ET0 must be nonnegative.
    Return :
        Tuple (new_storage, actual_et, overflow), all in mm.
    Raises :
        ValueError: Invalid inputs or an overflowing combined input.
    """
    """ Rain enters, available water meets ET demand, then excess leaves.
        This daily convention does not resolve timing within a real storm.
    """

    values = (storage, rain, et0, capacity)
    if any(isinstance(value, bool) for value in values):
        raise ValueError("Water inputs must be numbers, not booleans")
    try:
        storage, rain, et0, capacity = map(float, values)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("Water inputs must be finite numbers") from error
    if not all(map(isfinite, (storage, rain, et0, capacity))):
        raise ValueError("Water inputs must be finite numbers")
    if capacity <= 0 or not 0 <= storage <= capacity:
        raise ValueError("Require positive capacity and storage within capacity")
    if rain < 0 or et0 < 0:
        raise ValueError("Rain and ET0 must be nonnegative")

    available = storage + rain
    if not isfinite(available):
        raise ValueError("Combined water inputs are too large")
    actual_et = min(et0, available)
    remaining = available - actual_et
    overflow = max(0.0, remaining - capacity)
    new_storage = min(capacity, remaining)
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