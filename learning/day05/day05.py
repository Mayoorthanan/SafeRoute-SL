# Day 05 - Exploratory Data Analysis (EDA)
# SafeRoute-SL: Rainfall Statistics

import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "Rainfall_mm": [45, 80, 120, 150, 60, 95, 180, 110, 75, 200]
})

# Generate descriptive statistics
print("Descriptive Statistics")
print(data.describe())

# Calculate additional statistics
print("\nAverage Rainfall:", data["Rainfall_mm"].mean())
print("Median Rainfall:", data["Rainfall_mm"].median())
print("Standard Deviation:", data["Rainfall_mm"].std())

# Visualize rainfall distribution
plt.figure(figsize=(8, 5))
plt.hist(data["Rainfall_mm"], bins=5, edgecolor="black")

plt.title("Rainfall Distribution")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Frequency")
plt.grid(axis="y")

plt.show()
