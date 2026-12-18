# Day 06 - Data Visualization
# SafeRoute-SL: Rainfall Visualization

import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri",
            "Sat", "Sun"],
    "Rainfall_mm": [45, 80, 120, 150, 60, 95, 200]
})

# Line plot
plt.figure(figsize=(8, 5))
plt.plot(data["Day"], data["Rainfall_mm"], marker="o")
plt.title("Daily Rainfall Trend")
plt.xlabel("Day")
plt.ylabel("Rainfall (mm)")
plt.grid()
plt.show()

# Bar chart
plt.figure(figsize=(8, 5))
plt.bar(data["Day"], data["Rainfall_mm"])
plt.title("Daily Rainfall Comparison")
plt.xlabel("Day")
plt.ylabel("Rainfall (mm)")
plt.show()

# Box plot
plt.figure(figsize=(6, 5))
plt.boxplot(data["Rainfall_mm"])
plt.title("Rainfall Distribution and Outliers")
plt.ylabel("Rainfall (mm)")
plt.show()
