# Day 21 - Model Evaluation Metrics
# SafeRoute-SL: Evaluating Flood Prediction Performance

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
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

# Step 4: Initialize and train the Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Step 5: Predict flood labels for the test dataset
y_pred = model.predict(X_test)

# Step 6: Calculate evaluation metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)

# Step 7: Display the confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("SafeRoute-SL - Model Evaluation")
print("--------------------------------")
print("Confusion Matrix:")
print(cm)

# Step 8: Display individual confusion matrix values
tn, fp, fn, tp = cm.ravel()

print("\nConfusion Matrix Details:")
print("True Negatives:", tn)
print("False Positives:", fp)
print("False Negatives:", fn)
print("True Positives:", tp)

# Step 9: Display evaluation metrics
print("\nEvaluation Metrics:")
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)

# Step 10: Display the complete classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))
