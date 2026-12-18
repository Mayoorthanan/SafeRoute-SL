# Day 15 - Random Forest Feature Importance
# SafeRoute-SL: Identifying Important Flood Prediction Features

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier

# Step 1: Load the flood prediction dataset
data = pd.read_csv("data/sample_preview.csv")

# Step 2: Select input features and target variable
features = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

X = data[features]
y = data["target_flood_1d"]

# Step 3: Initialize the Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

# Step 4: Train the model using the dataset
model.fit(X, y)

# Step 5: Extract feature importance scores
importance = model.feature_importances_

# Step 6: Create a DataFrame for feature importance
importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": importance
})

# Step 7: Sort features from highest to lowest importance
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("Random Forest Feature Importance")
print("--------------------------------")
print(importance_df.to_string(index=False))

# Step 8: Visualize feature importance
plt.figure(figsize=(10, 6))

plt.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.title("SafeRoute-SL - Feature Importance")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()
