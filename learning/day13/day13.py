# Day 13 - Random Forest Hyperparameter Tuning
# SafeRoute-SL

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

# Load dataset
data = pd.read_csv("data/sample_preview.csv")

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

# Test different hyperparameter combinations
configurations = [
    {"max_depth": 2, "min_samples_split": 2, "min_samples_leaf": 1},
    {"max_depth": 3, "min_samples_split": 2, "min_samples_leaf": 1},
    {"max_depth": 5, "min_samples_split": 2, "min_samples_leaf": 1},
    {"max_depth": 2, "min_samples_split": 5, "min_samples_leaf": 1},
    {"max_depth": 2, "min_samples_split": 10, "min_samples_leaf": 1},
    {"max_depth": 2, "min_samples_split": 2, "min_samples_leaf": 2}
]

print("Random Forest Hyperparameter Comparison")
print("----------------------------------------")

for config in configurations:

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced",
        **config
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    flood_f1 = f1_score(y_test, predictions, pos_label=1)

    print("\nConfiguration:", config)
    print("Accuracy:", round(accuracy, 4))
    print("Flood F1-score:", round(flood_f1, 4))

print("\nHyperparameter comparison completed!")
