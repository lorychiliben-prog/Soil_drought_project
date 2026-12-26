from math import isfinite

import pandas as pd

def load_weather(path):
    """ Read, validate and sort consecutive daily weather.
    Arguments :
        path: CSV path with date, rain_mm and et0_mm.
    Returns :
        DataFrame with datetime dates and daily water depths in mm.
        Extra columns such as temp_c are preserved.
    Raises :
        ValueError: Invalid columns, values, dates or missing days.
    """
    try :
        weather = pd.read_csv(path)
    except pd.errors.EmptyDataError as error:
        raise ValueError("The weather file is empty") from error

    required = {"date", "rain_mm", "et0_mm"}
    missing = required.difference(weather.columns)
    if missing :
        raise ValueError(f"Missing weather columns: {', '.join(sorted(missing))}")
    if weather.empty :
        raise ValueError("The weather table has no daily records")

    weather["date"] = pd.to_datetime(
        weather["date"], format="%Y-%m-%d", errors="raise"
    )
    if weather["date"].isna().any():
        raise ValueError("Every daily record needs a date")

    for column in ("rain_mm", "et0_mm"):
        weather[column] = pd.to_numeric(weather[column], errors="raise")
        if not weather[column].map(isfinite).all() :
            raise ValueError(f"{column} must contain finite values")
        if weather[column].lt(0).any() :
            raise ValueError(f"{column} cannot be negative")

    if weather["date"].duplicated().any() :
        raise ValueError("Use one weather record per day")

    weather = weather.sort_values("date").reset_index(drop=True)
    gaps = weather["date"].diff().dropna()
    if gaps.ne(pd.Timedelta(days=1)).any() :
        raise ValueError("Provide consecutive daily records without gaps")
    return weather