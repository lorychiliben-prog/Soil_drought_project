import pandas as pd

def load_species_catalog(path):
    """ Read a sourced catalogue of local flora and fauna.
    Args :
        path : CSV path with the five required catalogue columns.
    Returns :
        DataFrame sorted by scientific_name; a header-only file is empty.
    Raises :
        ValueError : Missing fields, invalid group or non-HTTPS source.

        Required : scientific_name, common_name, group, habitat, source_url.
    """
    
    records = pd.read_csv(path)
    required = {"scientific_name", "common_name", "group", "habitat", "source_url"}
    missing = required.difference(records.columns)
    if missing:
        raise ValueError(f"Missing catalogue columns : {', '.join(sorted(missing))}")
    for column in required:
        if records[column].isna().any():
            raise ValueError(f"Every species record needs {column}")
        if records[column].astype(str).str.strip().eq("").any():
            raise ValueError(f"Every species record needs{column}")
        if not records["group"].isin(["flora", "fauna"]).all():
            raise ValueError("Species group must be flora or fauna")
        if not records["source_url"].str.startswith("https://").all():
            raise ValueError("Use HTTPS source links for species evidence")
        return records.sort_values("scientific_name").reset_index(drop=True)