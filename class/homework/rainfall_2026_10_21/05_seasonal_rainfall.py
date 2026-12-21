import matplotlib.pyplot as plt

# Monthly rainfall (mm)
rainfall = [65, 48, 55, 72, 80, 35,
            15, 25, 90, 110, 85, 70]

# Calculate seasonal rainfall
winter = rainfall[11] + rainfall[0] + rainfall[1]
spring = rainfall[2] + rainfall[3] + rainfall[4]
summer = rainfall[5] + rainfall[6] + rainfall[7]
autumn = rainfall[8] + rainfall[9] + rainfall[10]

# Seasons and values
seasons = ["Winter", "Spring", "Summer", "Autumn"]
values = [winter, spring, summer, autumn]

# Create pie chart
plt.pie(values, labels=seasons, autopct="%1.1f%%",
        colors=["lightblue", "lightgreen",
                "gold", "orange"],
        startangle=90)

# Add title
plt.title("Rainfall Distribution Across the Four Seasons")

# Display chart
plt.show()