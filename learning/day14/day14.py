# Day 14 - Cross-Validation and GridSearchCV
# SafeRoute-SL: Random Forest Hyperparameter Optimization

import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, StratifiedKFold

# Step 1: Load the flood prediction dataset
data = pd.read_csv("data/sample_preview.csv")

# Step 2: Select input features used for flood prediction
features = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

# X contains input features and y contains the target labels
X = data[features]
y = data["target_flood_1d"]

# Step 3: Initialize the Random Forest classifier
# n_estimators=200 creates 200 decision trees
# class_weight="balanced" adjusts weights based on class frequencies
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

# Step 4: Define the hyperparameter combinations to test
# GridSearchCV evaluates every possible combination
param_grid = {
    "max_depth": [2, 3, 5],
    "min_samples_split": [2, 5, 10],
    "min_samples_leaf": [1, 2]
}

# Step 5: Configure stratified 3-fold cross-validation
# The dataset is divided into three folds
# Each fold maintains approximately the same class distribution
cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

# Step 6: Configure GridSearchCV
# scoring="f1" selects configurations using the F1-score
# n_jobs=-1 uses all available CPU cores
grid_search = GridSearchCV(
    estimator=model,
    param_grid=param_grid,
    scoring="f1",
    cv=cv,
    n_jobs=-1
)

# Step 7: Train and evaluate all parameter combinations
grid_search.fit(X, y)

# Step 8: Display the best hyperparameter configuration
print("GridSearchCV Results")
print("--------------------")
print("Best Parameters:", grid_search.best_params_)
print("Best Cross-Validation F1:", grid_search.best_score_)

# Step 9: Display the five highest-ranked configurations
results = pd.DataFrame(grid_search.cv_results_)
results = results.sort_values("rank_test_score")

print("\nTop 5 Configurations")

print(
    results[
        ["params", "mean_test_score", "std_test_score", "rank_test_score"]
    ].head(5).to_string(index=False)
)