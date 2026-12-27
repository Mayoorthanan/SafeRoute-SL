# ============================================================
# Day 32 - Temporal Training Dataset Preparation
# Step 1: Inspect prediction dataset chronology
# ============================================================

import pandas as pd

DATASET_PATH = "data/sample_preview.csv"

# Load the dataset.
data = pd.read_csv(DATASET_PATH)

# Convert the observation date into datetime format.
data["date"] = pd.to_datetime(data["date"])

# Sort records by node and date.
data = data.sort_values(
    ["node_id", "date"]
).reset_index(drop=True)

# Display monitoring nodes and their record counts.
print("\nMonitoring Node Summary")
print("=======================")

print(
    data.groupby("node_id")["date"]
    .agg(["count", "min", "max"])
)

# Display the chronological date range.
print("\nDataset Date Range")
print("==================")

print("Start Date:", data["date"].min())
print("End Date:", data["date"].max())
print("Unique Dates:", data["date"].nunique())

# Check whether each node has unique observation dates.
duplicate_records = data.duplicated(
    subset=["node_id", "date"]
)

print("\nDuplicate Node-Date Records:", duplicate_records.sum())

# ============================================================
# Step 2: Create a global chronological date split
# ============================================================

# Get all unique dates in chronological order.
unique_dates = sorted(data["date"].unique())

# Use the first 80% of dates for training.
split_position = int(len(unique_dates) * 0.8)

# Identify the final training date.
train_end_date = unique_dates[split_position - 1]

# Assign each record based on its observation date.
data["temporal_split"] = data["date"].apply(
    lambda date: (
        "train" if date <= train_end_date else "test"
    )
)

print("\nGlobal Temporal Split")
print("=====================")

print("Training End Date:", train_end_date)
print("Training Dates:", data.loc[
    data["temporal_split"] == "train", "date"
].nunique())

print("Testing Dates:", data.loc[
    data["temporal_split"] == "test", "date"
].nunique())

print("\nSplit Distribution")
print("==================")

print(
    data.groupby(
        ["temporal_split", "node_id"]
    ).size()
)


# ============================================================
# Step 3: Apply a one-day purge gap
# ============================================================

# Identify the purge date between training and testing.
purge_date = unique_dates[split_position - 1]

# Set the final training cutoff before the purge date.
final_train_end = unique_dates[split_position - 2]

# Assign the final training, purge, and testing periods.
data["temporal_split"] = "purge"

data.loc[
    data["date"] <= final_train_end,
    "temporal_split"
] = "train"

data.loc[
    data["date"] > purge_date,
    "temporal_split"
] = "test"

print("\nTemporal Split with Purge Gap")
print("=============================")

print("Training End Date:", final_train_end)
print("Purge Date:", purge_date)
print("Testing Start Date:", unique_dates[split_position])

print("\nSplit Date Counts")
print("=================")

print(
    data.groupby("temporal_split")["date"]
    .nunique()
)

print("\nSplit Record Counts")
print("===================")

print(
    data.groupby(["temporal_split", "node_id"]).size()
)


# ============================================================
# Step 4: Validate temporal separation
# ============================================================

# Extract the unique dates assigned to each split.
train_dates = set(
    data.loc[data["temporal_split"] == "train", "date"]
)

purge_dates = set(
    data.loc[data["temporal_split"] == "purge", "date"]
)

test_dates = set(
    data.loc[data["temporal_split"] == "test", "date"]
)

# Check that no dates are shared between different splits.
no_date_overlap = (
    train_dates.isdisjoint(purge_dates)
    and train_dates.isdisjoint(test_dates)
    and purge_dates.isdisjoint(test_dates)
)

# Check that training ends before the purge period.
train_before_purge = max(train_dates) < min(purge_dates)

# Check that testing starts after the purge period.
purge_before_test = max(purge_dates) < min(test_dates)

# Check that every date belongs to exactly one split.
one_split_per_date = (
    data.groupby("date")["temporal_split"]
    .nunique()
    .eq(1)
    .all()
)

# Verify that exactly one date is used as the purge gap.
single_purge_date = len(purge_dates) == 1

print("\nTemporal Separation Validation")
print("================================")

print("No Date Overlap:", no_date_overlap)
print("Training Before Purge:", train_before_purge)
print("Purge Before Testing:", purge_before_test)
print("One Split Per Date:", one_split_per_date)
print("Single Purge Date:", single_purge_date)

all_temporal_checks = all([
    no_date_overlap,
    train_before_purge,
    purge_before_test,
    one_split_per_date,
    single_purge_date
])

print("\nAll Temporal Checks Passed:", all_temporal_checks)

# ============================================================
# Step 5: Prepare chronological training and testing datasets
# ============================================================

# Define the approved model input features.
FEATURE_COLUMNS = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]

TARGET_COLUMN = "target_flood_1d"

# Separate training and testing records.
train_data = data[
    data["temporal_split"] == "train"
].copy()

test_data = data[
    data["temporal_split"] == "test"
].copy()

# Create model input features and target labels.
X_train = train_data[FEATURE_COLUMNS].copy()
y_train = train_data[TARGET_COLUMN].copy()

X_test = test_data[FEATURE_COLUMNS].copy()
y_test = test_data[TARGET_COLUMN].copy()

# Preserve metadata separately from model inputs.
METADATA_COLUMNS = [
    "node_id",
    "date"
]

train_metadata = train_data[METADATA_COLUMNS].copy()
test_metadata = test_data[METADATA_COLUMNS].copy()

print("\nFinal Training and Testing Datasets")
print("===================================")

print("X_train Shape:", X_train.shape)
print("y_train Shape:", y_train.shape)

print("X_test Shape:", X_test.shape)
print("y_test Shape:", y_test.shape)

print("\nTraining Target Distribution")
print("============================")

print(y_train.value_counts().sort_index())

print("\nTesting Target Distribution")
print("===========================")

print(y_test.value_counts().sort_index())

# ============================================================
# Step 6: Validate final training and testing datasets
# ============================================================

# Check that only approved features are included.
feature_columns_valid = (
    list(X_train.columns) == FEATURE_COLUMNS
    and list(X_test.columns) == FEATURE_COLUMNS
)

# Check that the target is not included in model inputs.
target_excluded = (
    TARGET_COLUMN not in X_train.columns
    and TARGET_COLUMN not in X_test.columns
)

# Check that training and testing data contain no missing values.
no_missing_values = (
    not X_train.isnull().any().any()
    and not X_test.isnull().any().any()
    and not y_train.isnull().any()
    and not y_test.isnull().any()
)

# Check that features and targets have matching row counts.
row_counts_match = (
    len(X_train) == len(y_train)
    and len(X_test) == len(y_test)
)

# Check that metadata is kept outside model inputs.
metadata_separated = (
    "node_id" not in X_train.columns
    and "date" not in X_train.columns
    and "node_id" not in X_test.columns
    and "date" not in X_test.columns
)

# Check chronological separation.
chronological_order = (
    train_metadata["date"].max()
    < test_metadata["date"].min()
)

checks = {
    "Approved Features Only": feature_columns_valid,
    "Target Excluded From Features": target_excluded,
    "No Missing Values": no_missing_values,
    "Feature and Target Rows Match": row_counts_match,
    "Metadata Kept Separately": metadata_separated,
    "Chronological Order Preserved": chronological_order
}

print("\nFinal Dataset Integrity Validation")
print("===================================")

for check_name, passed in checks.items():
    print(f"{check_name}: {passed}")

print("\nAll Integrity Checks Passed:", all(checks.values()))