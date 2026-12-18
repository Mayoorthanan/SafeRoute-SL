# Day 07 - Correlation Analysis
# SafeRoute-SL: Rainfall and River Level Relationship

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create sample rainfall and river-level data
data = pd.DataFrame({
    "Rainfall_mm": [45, 60, 80, 95, 120, 150, 180, 200],
    "River_Level_m": [2.1, 2.3, 2.8, 3.0, 3.5, 4.2, 4.8, 5.2]
})

# Calculate correlation
correlation = data.corr()

print("Correlation Matrix:")
print(correlation)

print("\nRainfall and River Level Correlation:")
print(data["Rainfall_mm"].corr(data["River_Level_m"]))

# Visualize correlation using a heatmap
plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Rainfall and River Level Correlation")
plt.show()
