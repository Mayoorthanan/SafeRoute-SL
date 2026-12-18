# Day 24 - Precision-Recall Curve
# SafeRoute-SL: Visualizing Precision and Recall at Different Thresholds

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_recall_curve, average_precision_score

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

# Step 5: Calculate Flood probabilities
probabilities = model.predict_proba(X_test)[:, 1]

# Step 6: Calculate precision and recall at different thresholds
precision, recall, thresholds = precision_recall_curve(
    y_test,
    probabilities
)

# Step 7: Calculate average precision score
average_precision = average_precision_score(y_test, probabilities)

# Step 8: Plot the Precision-Recall curve
plt.figure(figsize=(8, 6))
plt.plot(recall, precision, marker=".", label="Random Forest")

# Step 9: Add plot labels and title
plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("SafeRoute-SL - Precision-Recall Curve")
plt.legend()
plt.grid(True)

# Step 10: Display the average precision score
print("Average Precision:", average_precision)

plt.tight_layout()
plt.show()
