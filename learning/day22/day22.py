# Day 22 - Classification Threshold Tuning
# SafeRoute-SL: Testing Different Flood Prediction Thresholds

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)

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

# Step 5: Get predicted probabilities for the Flood class
flood_probabilities = model.predict_proba(X_test)[:, 1]

# Step 6: Define classification thresholds to compare
thresholds = [0.5, 0.3, 0.1]

# Step 7: Evaluate the model using each threshold
print("SafeRoute-SL - Threshold Tuning")
print("--------------------------------")

for threshold in thresholds:

    # Convert probabilities into Flood or Non-Flood predictions
    y_pred = (flood_probabilities >= threshold).astype(int)

    # Calculate the confusion matrix
    cm = confusion_matrix(y_test, y_pred)

    # Calculate precision, recall, and F1 score
    precision = precision_score(y_test, y_pred, zero_division=0)
    recall = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)

    # Display the evaluation results
    print(f"\nThreshold: {threshold}")
    print("Confusion Matrix:")
    print(cm)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)
