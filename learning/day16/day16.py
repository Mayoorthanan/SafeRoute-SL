# Day 16 - Correlation Analysis
# SafeRoute-SL: Understanding Relationships Between Flood Features

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Step 1: Load the dataset
data = pd.read_csv("data/sample_preview.csv")

# Step 2: Select numerical columns for correlation analysis
columns = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl",
    "flood_state",
    "target_flood_1d"
]

correlation_data = data[columns]

# Step 3: Calculate the Pearson correlation matrix
correlation_matrix = correlation_data.corr()

# Step 4: Display correlation values
print("Feature Correlation Matrix")
print("--------------------------")
print(correlation_matrix)

# Step 5: Visualize the correlation matrix
plt.figure(figsize=(12, 8))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("SafeRoute-SL - Feature Correlation Heatmap")
plt.tight_layout()
plt.show()
