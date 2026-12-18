# Day 28 - Probability Calibration using Sigmoid
# SafeRoute-SL: Improving Flood Prediction Probabilities

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import brier_score_loss

# Step 1: Load the flood prediction dataset
data = pd.read_csv("data/sample_preview.csv")

# Step 2: Select input features and target labels
features = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

X = data[features]
y = data["target_flood_1d"]

# Step 3: Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Initialize the Random Forest classifier
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

# Step 5: Create a sigmoid-calibrated classifier
calibrated_model = CalibratedClassifierCV(
    estimator=model,
    method="sigmoid",
    cv=3
)

# Step 6: Train the calibrated model
calibrated_model.fit(X_train, y_train)

# Step 7: Train the original model for comparison
model.fit(X_train, y_train)

# Step 8: Generate probabilities from both models
original_probabilities = model.predict_proba(X_test)[:, 1]
calibrated_probabilities = calibrated_model.predict_proba(X_test)[:, 1]

# Step 9: Calculate Brier Scores
original_brier = brier_score_loss(y_test, original_probabilities)
calibrated_brier = brier_score_loss(y_test, calibrated_probabilities)

# Step 10: Display probability comparison
print("SafeRoute-SL - Probability Calibration")
print("--------------------------------------")

print("\nOriginal Probabilities:")
print(original_probabilities)

print("\nCalibrated Probabilities:")
print(calibrated_probabilities)

print("\nBrier Score Comparison:")
print("Original Brier Score:", original_brier)
print("Calibrated Brier Score:", calibrated_brier)

if calibrated_brier < original_brier:
    print("\nResult: Calibration improved the Brier Score.")
else:
    print("\nResult: Calibration did not improve the Brier Score.")
