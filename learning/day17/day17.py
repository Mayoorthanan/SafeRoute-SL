# Day 17 - Permutation Feature Importance
# SafeRoute-SL: Measuring Feature Contribution on Unseen Data

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance

# Step 1: Load the dataset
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

# Step 3: Split data into training and testing sets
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

# Step 5: Calculate permutation importance on test data
# Each feature is shuffled to measure the decrease in model performance
result = permutation_importance(
    model,
    X_test,
    y_test,
    scoring="f1",
    n_repeats=30,
    random_state=42
)

# Step 6: Create a DataFrame with importance scores
importance_df = pd.DataFrame({
    "Feature": features,
    "Importance_Mean": result.importances_mean,
    "Importance_Std": result.importances_std
})

# Step 7: Sort features by mean importance
importance_df = importance_df.sort_values(
    by="Importance_Mean",
    ascending=False
)

print("Permutation Feature Importance")
print("--------------------------------")
print(importance_df.to_string(index=False))

