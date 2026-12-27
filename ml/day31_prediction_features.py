# ============================================================
# Day 31 - Prediction-Time Feature Engineering
# Step 1: Establish the prediction timeline
# ============================================================

import pandas as pd

DATASET_PATH = "data/sample_preview.csv"

# Load the dataset.
data = pd.read_csv(DATASET_PATH)

# Convert the date column into datetime format.
data["date"] = pd.to_datetime(data["date"])

# Sort records by monitoring node and observation date.
data = data.sort_values(
    ["node_id", "date"]
).reset_index(drop=True)

# The features are observed on day t.
data["feature_observation_date"] = data["date"]

# Predictions are issued at the start of the following day.
data["prediction_issue_date"] = (
    data["date"] + pd.Timedelta(days=1)
)

# The prediction target belongs to the issue date.
data["target_date"] = data["prediction_issue_date"]

print("\nPrediction Timeline")
print("===================")

print(
    data[
        [
            "node_id",
            "feature_observation_date",
            "prediction_issue_date",
            "target_date",
            "target_flood_1d"
        ]
    ].head(10).to_string(index=False)
)


# ============================================================
# Step 2: Create the prediction-time feature set
# ============================================================

# Define the numerical features allowed as model inputs.
FEATURE_COLUMNS = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

# Keep only the features and prediction timeline information.
prediction_data = data[
    [
        "node_id",
        "feature_observation_date",
        "prediction_issue_date",
        "target_date",
        *FEATURE_COLUMNS,
        "target_flood_1d"
    ]
].copy()

print("\nPrediction Feature Set")
print("======================")

print(
    prediction_data.head(10).to_string(index=False)
)

# Verify that observations precede the prediction issue date.
valid_feature_timing = (
    prediction_data["feature_observation_date"]
    < prediction_data["prediction_issue_date"]
)

# Verify that the target date matches the prediction issue date.
valid_target_timing = (
    prediction_data["target_date"]
    == prediction_data["prediction_issue_date"]
)

print("\nPrediction-Time Validation")
print("==========================")

print(
    "Features Before Prediction:",
    valid_feature_timing.all()
)

print(
    "Target Date Matches Issue Date:",
    valid_target_timing.all()
)

print("\nFeature Input Shape:", prediction_data[FEATURE_COLUMNS].shape)
print("Target Shape:", prediction_data["target_flood_1d"].shape)


# ============================================================
# Step 3: Enforce the previous-day prediction cutoff
# ============================================================

print("\nStrict Prediction Cutoff Validation")
print("====================================")

# Calculate the age of each feature observation.
prediction_data["feature_age_days"] = (
    prediction_data["prediction_issue_date"]
    - prediction_data["feature_observation_date"]
).dt.days

# Only observations from exactly one day before prediction are allowed.
valid_previous_day = (
    prediction_data["feature_age_days"] == 1
)

# Check that all required model features are available.
complete_features = (
    prediction_data[FEATURE_COLUMNS]
    .notna()
    .all(axis=1)
)

# Check that every prediction row has a target.
complete_targets = (
    prediction_data["target_flood_1d"].notna()
)

# Each monitoring node should have only one record per issue date.
unique_prediction_dates = ~prediction_data.duplicated(
    subset=["node_id", "prediction_issue_date"]
)

print("Previous-Day Cutoff Passed:", valid_previous_day.all())
print("Complete Feature Rows:", complete_features.sum())
print("Complete Target Rows:", complete_targets.sum())
print("Unique Node-Issue Dates:", unique_prediction_dates.all())

print("\nPrediction Rows Rejected")
print("========================")

rejected_rows = ~(
    valid_previous_day
    & complete_features
    & complete_targets
    & unique_prediction_dates
)

print(rejected_rows.sum())

# Keep only rows that satisfy all prediction requirements.
valid_prediction_data = prediction_data.loc[
    ~rejected_rows
].copy()

print("\nValidated Prediction Dataset")
print("=============================")

print("Original Rows:", len(prediction_data))
print("Valid Rows:", len(valid_prediction_data))
print("Feature Shape:", valid_prediction_data[FEATURE_COLUMNS].shape)
print("Target Shape:", valid_prediction_data["target_flood_1d"].shape)


# ============================================================
# Step 4: Separate model inputs from prediction metadata
# ============================================================

# Create the model input using only the approved features.
X = valid_prediction_data[FEATURE_COLUMNS].copy()

# Keep the prediction target separate from the input features.
y = valid_prediction_data["target_flood_1d"].copy()

# Preserve dates and node IDs for tracking and later analysis.
prediction_metadata = valid_prediction_data[
    [
        "node_id",
        "feature_observation_date",
        "prediction_issue_date",
        "target_date"
    ]
].copy()

# Verify that the model inputs contain only approved features.
assert list(X.columns) == FEATURE_COLUMNS

# Verify that input and target rows remain aligned.
assert X.index.equals(y.index)

# Verify that metadata and model inputs have matching row counts.
assert len(prediction_metadata) == len(X)

print("\nFinal Model Dataset")
print("===================")

print("X Shape:", X.shape)
print("y Shape:", y.shape)
print("Metadata Shape:", prediction_metadata.shape)

print("\nModel Input Columns:")
print(list(X.columns))

print("\nPrediction Metadata:")
print(prediction_metadata.head().to_string(index=False))


# ============================================================
# Step 5: Final dataset integrity checks
# ============================================================

print("\nFinal Dataset Integrity Check")
print("=============================")

# Verify that model inputs contain only approved features.
feature_columns_valid = (
    list(X.columns) == FEATURE_COLUMNS
)

# Verify that the target is not included in model inputs.
target_excluded = (
    "target_flood_1d" not in X.columns
)

# Verify that metadata is not included in model inputs.
metadata_excluded = (
    not any(
        column in X.columns
        for column in prediction_metadata.columns
    )
)

# Verify that all datasets contain the same number of rows.
row_counts_match = (
    len(X) == len(y) == len(prediction_metadata)
)

# Verify that all model input values are numeric.
numeric_features = (
    X.select_dtypes(include="number").shape[1]
    == len(FEATURE_COLUMNS)
)

print("Approved Features Only:", feature_columns_valid)
print("Target Excluded:", target_excluded)
print("Metadata Excluded:", metadata_excluded)
print("Row Counts Match:", row_counts_match)
print("All Features Numeric:", numeric_features)

all_checks_passed = all([
    feature_columns_valid,
    target_excluded,
    metadata_excluded,
    row_counts_match,
    numeric_features
])

print("\nAll Integrity Checks Passed:", all_checks_passed)
