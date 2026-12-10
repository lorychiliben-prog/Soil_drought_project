import matplotlib.pyplot as plt

# Months
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Monthly rainfall in mm
rainfall = [65, 48, 55, 72, 80, 35,
            15, 25, 90, 110, 85, 70]

# Classify months using a loop
colors = []

for amount in rainfall:
    if amount < 30:
        colors.append("red")
    else:
        colors.append("blue")

# Create bar chart
plt.bar(months, rainfall, color=colors)

# Add dashed reference line at 30 mm
plt.axhline(y=30, color="black",
            linestyle="--", label="Dry threshold (30 mm)")

# Add legend
from matplotlib.patches import Patch

legend_items = [
    Patch(color="red", label="Dry months (<30 mm)"),
    Patch(color="blue", label="Other months (>=30 mm)")
]

plt.legend(handles=legend_items +
           [plt.Line2D([0], [0], color="black",
                       linestyle="--", label="30 mm threshold")])

# Add title and labels
plt.title("Monthly Rainfall and Dry Months")
plt.xlabel("Months")
plt.ylabel("Rainfall (mm)")

# Add horizontal grid
plt.grid(axis="y", linestyle=":", alpha=0.5)

# Display chart
plt.show()