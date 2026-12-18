# Day 03 - NumPy and Pandas
# SafeRoute-SL: Rainfall Data Analysis

import numpy as np
import pandas as pd

# Store daily rainfall values using NumPy
rainfall = np.array([45, 80, 120, 150, 60])

# Calculate basic statistics
print("Rainfall Data Analysis")
print("----------------------")
print("Rainfall values:", rainfall)
print("Total rainfall:", np.sum(rainfall), "mm")
print("Average rainfall:", np.mean(rainfall), "mm")
print("Maximum rainfall:", np.max(rainfall), "mm")
print("Minimum rainfall:", np.min(rainfall), "mm")

# Create a Pandas DataFrame
data = pd.DataFrame({
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "Rainfall_mm": rainfall
})

print("\nRainfall DataFrame:")
print(data)

# Identify days with heavy rainfall
heavy_rainfall = data[data["Rainfall_mm"] > 100]

print("\nDays with heavy rainfall:")
print(heavy_rainfall)
