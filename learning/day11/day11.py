# Day 11 - Random Forest Parameters
# SafeRoute-SL: Understanding Important ML Parameters

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("data/sample_preview.csv")

# Select features and target
features = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

X = data[features]
y = data["target_flood_1d"]

# Display original class distribution
print("Original Dataset Distribution")
print("------------------------------")
print(y.value_counts())

# Split dataset using stratify
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Display training and testing distributions
print("\nTraining Distribution")
print("---------------------")
print(y_train.value_counts())

print("\nTesting Distribution")
print("--------------------")
print(y_test.value_counts())

# Initialize Random Forest
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    class_weight="balanced",
    random_state=42
)

# Train model
model.fit(X_train, y_train)

print("\nRandom Forest Parameters")
print("------------------------")
print("Number of Trees:", model.n_estimators)
print("Maximum Depth:", model.max_depth)
print("Class Weight:", model.class_weight)

print("\nModel training completed successfully!")
