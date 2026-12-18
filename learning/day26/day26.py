# Day 26 - ROC vs Precision-Recall Comparison
# SafeRoute-SL: Comparing Two Model Evaluation Curves

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    roc_curve,
    roc_auc_score,
    precision_recall_curve,
    average_precision_score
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

# Step 5: Calculate Flood prediction probabilities
probabilities = model.predict_proba(X_test)[:, 1]

# Step 6: Calculate ROC curve and AUC score
fpr, tpr, roc_thresholds = roc_curve(y_test, probabilities)
auc_score = roc_auc_score(y_test, probabilities)

# Step 7: Calculate Precision-Recall curve and Average Precision
precision, recall, pr_thresholds = precision_recall_curve(
    y_test,
    probabilities
)

average_precision = average_precision_score(y_test, probabilities)

# Step 8: Display evaluation scores
print("SafeRoute-SL - ROC vs PR Comparison")
print("-----------------------------------")
print("ROC AUC:", auc_score)
print("Average Precision:", average_precision)

# Step 9: Plot the ROC curve
plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, marker=".", label=f"ROC AUC = {auc_score:.3f}")
plt.plot([0, 1], [0, 1], linestyle="--", label="Random Classifier")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("SafeRoute-SL - ROC Curve")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Step 10: Plot the Precision-Recall curve
plt.figure(figsize=(8, 6))
plt.plot(recall, precision, marker=".", label=f"Average Precision = {average_precision:.3f}")
plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("SafeRoute-SL - Precision-Recall Curve")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
