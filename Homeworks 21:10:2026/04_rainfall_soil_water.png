import matplotlib.pyplot as plt

# Months
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Monthly rainfall (mm)
rainfall = [65, 48, 55, 72, 80, 35,
            15, 25, 90, 110, 85, 70]

# Soil storage parameters
storage = 50
max_storage = 100
water_loss = 40

# Calculate end-of-month soil storage
soil_storage = []

for amount in rainfall:
    storage = storage + amount - water_loss
    storage = max(0, min(storage, max_storage))
    soil_storage.append(storage)

# Plot rainfall
plt.plot(months, rainfall, marker="o",
         color="blue", label="Rainfall (mm)")

# Plot soil storage
plt.plot(months, soil_storage, marker="s",
         color="green", label="Soil storage (mm)")

# Title and labels
plt.title("Monthly Rainfall and Soil Water Storage")
plt.xlabel("Months")
plt.ylabel("Water (mm)")

# Legend and grid
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Display chart
plt.show()