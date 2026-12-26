from math import isfinite

def apply_weather_scenario(weather, rain_factor=1.0, et0_factor=1.0):
    """ Return a scaled copy of daily weather.
    Args :
    validated weather and nonnegative factors.
    Returns :
    a new weather DataFrame.
    Raises :
    ValueError for invalid factors.
    """
    raise NotImplementedError