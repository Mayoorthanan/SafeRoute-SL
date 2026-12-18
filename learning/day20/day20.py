# Day 20 - SHAP Force Plot
# SafeRoute-SL: Visualizing Feature Contributions to Flood Prediction

import pandas as pd
import shap
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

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

# Step 4: Initialize and train the Random Forest classifier
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Step 5: Create a SHAP TreeExplainer
explainer = shap.TreeExplainer(model)

# Step 6: Calculate SHAP explanations for test samples
shap_explanation = explainer(X_test)

# Step 7: Extract explanations for the Flood class
flood_explanation = shap_explanation[:, :, 1]

# Step 8: Generate a force plot for the first test sample
shap.plots.force(
    flood_explanation[0],
    matplotlib=True,
    contribution_threshold=0
)

plt.title("SafeRoute-SL - SHAP Force Plot")
plt.tight_layout()
plt.show()
