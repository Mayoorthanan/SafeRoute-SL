# Day 27 - Probability Calibration
# SafeRoute-SL: Evaluating Prediction Probability Quality

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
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

# Step 4: Train the Random Forest classifier
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Step 5: Calculate Flood prediction probabilities
probabilities = model.predict_proba(X_test)[:, 1]

# Step 6: Calculate the model's Brier Score
model_brier = brier_score_loss(y_test, probabilities)

# Step 7: Calculate the baseline probability using training data
baseline_probability = y_train.mean()

# Step 8: Create baseline predictions for the test samples
baseline_predictions = np.full(
    shape=len(y_test),
    fill_value=baseline_probability
)

# Step 9: Calculate the baseline Brier Score
baseline_brier = brier_score_loss(y_test, baseline_predictions)

# Step 10: Display the comparison
print("SafeRoute-SL - Brier Score Evaluation")
print("-------------------------------------")
print("Model Brier Score:", model_brier)
print("Baseline Brier Score:", baseline_brier)

if model_brier < baseline_brier:
    print("Result: Model probabilities outperform the baseline.")
else:
    print("Result: Baseline probabilities perform better.")
