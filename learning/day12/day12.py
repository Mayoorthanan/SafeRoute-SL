# Day 12 - Decision Tree vs Random Forest
# SafeRoute-SL: Algorithm Comparison

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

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

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Initialize Decision Tree
decision_tree = DecisionTreeClassifier(
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

# Initialize Random Forest
random_forest = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

# Train both models
decision_tree.fit(X_train, y_train)
random_forest.fit(X_train, y_train)

# Make predictions
dt_predictions = decision_tree.predict(X_test)
rf_predictions = random_forest.predict(X_test)

# Calculate accuracy
dt_accuracy = accuracy_score(y_test, dt_predictions)
rf_accuracy = accuracy_score(y_test, rf_predictions)

# Display comparison
print("Decision Tree vs Random Forest")
print("--------------------------------")
print("Decision Tree Accuracy:", dt_accuracy)
print("Random Forest Accuracy:", rf_accuracy)

print("\nDecision Tree Classification Report")
print("------------------------------------")
print(classification_report(y_test, dt_predictions, zero_division=0))

print("\nRandom Forest Classification Report")
print("------------------------------------")
print(classification_report(y_test, rf_predictions, zero_division=0))

