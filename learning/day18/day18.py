# Day 18 - SHAP Summary Plot
# SafeRoute-SL: Explainable AI for Flood Prediction

import pandas as pd
import shap
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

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

# Step 3: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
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

# Step 5: Create a SHAP TreeExplainer
explainer = shap.TreeExplainer(model)

# Step 6: Calculate SHAP values for test samples
shap_values = explainer.shap_values(X_test)

# Step 7: Extract SHAP values for the Flood class
# Binary classification output contains values for both classes
flood_shap_values = shap_values[:, :, 1]

# Step 8: Generate the SHAP summary plot
shap.summary_plot(
    flood_shap_values,
    X_test,
    show=False
)

plt.title("SafeRoute-SL - SHAP Summary Plot")
plt.tight_layout()
plt.show()
