import matplotlib.pyplot as plt

# Months and monthly rainfall (mm)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

rainfall = [65, 48, 55, 72, 80, 35,
            15, 25, 90, 110, 85, 70]

# Calculate cumulative rainfall
cumulative = []
total = 0

for amount in rainfall:
    total += amount
    cumulative.append(total)

# Calculate soil-water storage
storage = 50
soil_storage = []

for amount in rainfall:
    storage = storage + amount - 40
    storage = max(0, min(storage, 100))
    soil_storage.append(storage)

# Identify dry months
colors = []

for amount in rainfall:
    if amount < 30:
        colors.append("red")
    else:
        colors.append("blue")

# Create a 2 x 2 figure
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# 1. Monthly rainfall
axes[0, 0].bar(months, rainfall, color="skyblue")
axes[0, 0].set_title("Monthly Rainfall")
axes[0, 0].set_xlabel("Months")
axes[0, 0].set_ylabel("Rainfall (mm)")
axes[0, 0].grid(axis="y", linestyle="--", alpha=0.5)

# Highlight wettest month
wettest = max(rainfall)
position = rainfall.index(wettest)
axes[0, 0].bar(months[position], wettest, color="red")

# 2. Cumulative rainfall
axes[0, 1].plot(months, cumulative,
                marker="o", color="green")
axes[0, 1].set_title("Cumulative Rainfall")
axes[0, 1].set_xlabel("Months")
axes[0, 1].set_ylabel("Cumulative Rainfall (mm)")
axes[0, 1].grid(axis="y", linestyle="--", alpha=0.5)

# Annotate annual total
axes[0, 1].annotate(f"{total} mm",
                    xy=(11, total),
                    xytext=(8, total - 100),
                    arrowprops=dict(arrowstyle="->"))

# 3. Dry-month detection
axes[1, 0].bar(months, rainfall, color=colors)
axes[1, 0].axhline(y=30, color="black",
                   linestyle="--", label="30 mm threshold")
axes[1, 0].set_title("Dry-Month Detection")
axes[1, 0].set_xlabel("Months")
axes[1, 0].set_ylabel("Rainfall (mm)")
axes[1, 0].legend()
axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

# 4. Soil-water storage
axes[1, 1].plot(months, soil_storage,
                marker="s", color="purple",
                label="Soil storage")
axes[1, 1].plot(months, rainfall,
                marker="o", color="blue",
                label="Rainfall")
axes[1, 1].set_title("Soil-Water Storage")
axes[1, 1].set_xlabel("Months")
axes[1, 1].set_ylabel("Water (mm)")
axes[1, 1].legend()
axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

# Main title
fig.suptitle("Annual Rainfall and Soil-Water Analysis",
             fontsize=16, fontweight="bold")

# Adjust layout
plt.tight_layout()

# Display figure
plt.show()