def summarize_monthly(df):
    """ Compute monthly sums of precipitation, demand, actual ET, overflow.
    Args :
        df: daily simulated DataFrame with datetime date column.
    Return :
        Month-indexed DataFrame of sums in mm/month.
    """
    result = df.copy()
    result["month"] = result["date"].dt.to_period("M")
    columns = ["rain_mm", "et0_mm", "actual_et_mm", "overflow_mm"]
    return result.groupby("month")[columns].sum()

def count_dry_days(df):
    """ Count days when the educational soil threshold is crossed.
    Args :
        df: simulated DataFrame with boolean dry_flag.
    Return :
        Integer number of True values in dry_flag.
    """
    return int(df["dry_flag"].sum())

# Quick isolated test :
if __name__ == "__main__":
    import pandas as pd

    example = pd.DataFrame({
        "dry_flag": [False, True, False, True]
    })
    print(count_dry_days(example))
