# Day 23 - Threshold Comparison
# SafeRoute-SL: Comparing Flood Classification Thresholds

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, f1_score

# Step 1: Load the flood prediction dataset
data = pd.read_csv("data/sample_preview.csv")

# Step 2: Select features and target
features = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

X = data[features]
y = data["target_flood_1d"]

# Step 3: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Train the Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Step 5: Predict Flood probabilities
probabilities = model.predict_proba(X_test)[:, 1]

# Step 6: Define thresholds for comparison
thresholds = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]

# Step 7: Evaluate every threshold
print("SafeRoute-SL - Threshold Comparison")
print("-----------------------------------")

for threshold in thresholds:

    # Convert probabilities into binary predictions
    predictions = (probabilities >= threshold).astype(int)

    # Calculate evaluation metrics
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    # Display results
    print(f"\nThreshold: {threshold:.2f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
