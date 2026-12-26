from math import isfinite

def apply_weather_scenario(weather, rain_factor=1.0, et0_factor=1.0):
    """ Scale validated daily weather without changing the original.
    Args :
    weather: Validated daily weather DataFrame.
    rain_factor, et0_factor: Finite nonnegative multipliers.
    Returns :
    New DataFrame with scaled rain_mm and et0_mm columns.
    Raises :
    ValueError: Invalid factors or nonfinite scaled values.
    """
    """ Factors define scenarios, not a calibrated temperature/ET law.
    """
    factors = (rain_factor, et0_factor)
    if any(isinstance(value, bool) for value in factors):
        raise ValueError("Scenario factors must be numbers")
    try:
        rain_factor, et0_factor = map(float, factors)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("Scenario factors must be finite numbers") from error
    if not all(isfinite(x) and x >= 0 for x in (rain_factor, et0_factor)):
        raise ValueError("Scenario factors must be finite and nonnegative")

    result = weather.copy(deep=True)
    result["rain_mm"] *= rain_factor
    result["et0_mm"] *= et0_factor
    for column in ("rain_mm", "et0_mm"):
        if not result[column].map(isfinite).all():
            raise ValueError("Scaled weather inputs are too large")
    return result