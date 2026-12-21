"""Five-minute opening demo: CSV -> monthly soil balance -> graph.
Uses data/raw/marseille_practice_2025.csv relative to the repository.
Data are synthetic practice values, NOT measured Marseille observations.
"""
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

data_path = Path(__file__).resolve().parents[1] / 'data' / 'raw' / 'marseille_practice_2025.csv'
weather = pd.read_csv(data_path)
print(weather.head())  # Explore the first five rows
months = weather['month'].tolist()
rain = weather['rainfall_mm'].tolist()
et = weather['et_mm'].tolist()

capacity, storage, soil = 150, 90, []
for p, e in zip(rain, et):
    storage = max(0, min(capacity, storage + p - e))
    soil.append(storage)

fig, axes = plt.subplots(2, 1, sharex=True, figsize=(9, 6))
axes[0].bar(months, rain, color='skyblue')
axes[0].set_ylabel('Rainfall (mm)')
axes[1].plot(months, soil, marker='o', color='purple')
axes[1].axhline(capacity, linestyle='--', label='Soil capacity')
axes[1].set_ylabel('Soil water (mm)')
axes[1].legend()
plt.suptitle('A climate CSV becomes a soil-water story! (Synthetic data)')
plt.tight_layout()
plt.show()
