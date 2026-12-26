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
    raise NotImplementedError