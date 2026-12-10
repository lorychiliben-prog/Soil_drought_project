def summarize_monthly(df):
    """ Compute monthly sums of precipitation, demand, actual ET, overflow.
    Args :
        df: daily simulated DataFrame with datetime date column.
    Return :
        Month-indexed DataFrame of sums in mm/month.
    """
    raise NotImplementedError

def count_dry_days(df):
    """ Count days when the educational soil threshold is crossed.
    Args :
        df: simulated DataFrame with boolean dry_flag.
    Return :
        Integer number of True values in dry_flag.
    """
    raise NotImplementedError