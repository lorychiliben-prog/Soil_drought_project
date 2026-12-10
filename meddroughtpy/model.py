def update_soil_water(storage, rain, et0, capacity):
    """ Compute one day of the bounded soil-water balance.
    Args :
        storage, rain, et0, capacity: millimetres; capacity > 0.
    Return :
        (new_storage, actual_et, overflow), all in mm.
    """
    raise NotImplementedError

def simulate_soil_water(weather, capacity=100.0, initial_storage=50.0):
    """ Apply the one-day update to each weather row in sequence.
    Args :
        weather: validated daily DataFrame; capacity, initial_storage: mm.
    Return :
        New DataFrame with soil_water_mm, actual_et_mm, overflow_mm, soil_fraction, dry_flag.
    """
    raise NotImplementedError