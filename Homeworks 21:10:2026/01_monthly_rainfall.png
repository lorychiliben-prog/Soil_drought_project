import matplotlib.pyplot as plt

# Months
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Monthly rainfall in mm (example data)
rainfall = [65, 48, 55, 72, 80, 35,
            15, 25, 90, 110, 85, 70]

# Find the wettest month
wettest = max(rainfall)
position = rainfall.index(wettest)

# Set bar colors
colors = ["skyblue"] * 12
colors[position] = "red"

# Create the bar chart
plt.bar(months, rainfall, color=colors)

# Add title and labels
plt.title("Monthly Rainfall")
plt.xlabel("Months")
plt.ylabel("Rainfall (mm)")

# Add horizontal grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Display the chart
plt.show()