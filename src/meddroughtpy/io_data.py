from math import isfinite

import pandas as pd

def load_weather(path):
    """ Read daily weather data, validate it, sort it by date
    Args :
        path : Path or string naming a CSV file.
    Return :
        DataFrame with data (datetime), rain_mm and et0_mm (mm/day).
    """
    raise NotImplementedError