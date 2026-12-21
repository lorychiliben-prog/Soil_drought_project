from pathlib import Path
import matplotlib.pyplot as plt

""" This file will help me create new plots. """
def plot_weather_and_storage(df, output_path, capacity=100.0):
    """ Plot rainfall and simulated storage; write a PNG file.
    Args :
        df: simulated DataFrame; output_path: location; capacity: mm.
    Return :
        None; a PNG image appears at output_path.
    """
    """ Save rainfall and storage PNG."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
    ax1.bar(df["date"], df["rain_mm"])
    ax1.set_ylabel("Rainfall (mm/day)")
    ax1.set_title("Rainfall and soil water")
    ax2.plot(df["date"], df["soil_water_mm"], label="Soil water")
    ax2.axhline(capacity*0.30, ls="--", label="30% threshold")
    ax2.set_ylabel("Soil water (mm)")
    ax2.set_xlabel("Date")
    ax2.set_ylim(0, capacity*1.05)
    ax2.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=160)
    plt.close(fig)
    raise NotImplementedError