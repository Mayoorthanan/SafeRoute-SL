# Day 08 - Introduction to Machine Learning
# SafeRoute-SL: Features and Target

import pandas as pd

# Load the sample flood dataset
data = pd.read_csv("data/sample_preview.csv")

# Select input features
X = data[
    [
        "precipitation_sum",
        "precip_sum_7d",
        "soil_wet_top",
        "discharge",
        "discharge_pctl"
    ]
]

# Select the target variable
y = data["target_flood_1d"]

# Display dataset information
print("Machine Learning Dataset")
print("-------------------------")

print("\nFeature Data (X):")
print(X.head())

print("\nTarget Data (y):")
print(y.head())

print("\nFeature Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nTarget Class Distribution:")
print(y.value_counts())

print("\nTarget Meaning:")
print("0 = Non-Flood")
print("1 = Flood")
