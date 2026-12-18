# Day 04 - Pandas Data Cleaning
# SafeRoute-SL: Handling Missing and Duplicate Data

import pandas as pd
import numpy as np

data = pd.DataFrame({
    "Location": ["Chava", "Jaffna", "Kandy", "Chava", "Colombo"],
    "Rainfall_mm": [120, np.nan, 85, 120, np.nan],
    "River_Level_m": [5.2, 4.1, np.nan, 5.2, 3.8]
})

print("Original Dataset:")
print(data)

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Records:")
print(data.duplicated().sum())

# Fill missing values with column averages
data["Rainfall_mm"] = data["Rainfall_mm"].fillna(
    data["Rainfall_mm"].mean()
)

data["River_Level_m"] = data["River_Level_m"].fillna(
    data["River_Level_m"].mean()
)

# Remove duplicate records
data = data.drop_duplicates().reset_index(drop=True)

print("\nCleaned Dataset:")
print(data)

print("\nRemaining Missing Values:")
print(data.isnull().sum())
