import matplotlib.pyplot as plt

# Months
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Monthly rainfall in mm
rainfall = [65, 48, 55, 72, 80, 35,
            15, 25, 90, 110, 85, 70]

# Create cumulative rainfall list using a loop
cumulative = []
total = 0

for amount in rainfall:
    total += amount
    cumulative.append(total)

# Plot line graph with markers
plt.plot(months, cumulative, marker="o", color="blue")

# Add title and labels
plt.title("Cumulative Annual Rainfall")
plt.xlabel("Months")
plt.ylabel("Cumulative Rainfall (mm)")

# Add horizontal grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Annotate final annual amount
plt.annotate(f"{total} mm",
             xy=(11, total),
             xytext=(9, total + 50),
             arrowprops=dict(arrowstyle="->"))

# Display graph
plt.show()