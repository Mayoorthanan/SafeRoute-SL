
# ============================================================
# Day 29 - SafeRoute-SL Dataset Development
# Purpose:
#   1. Load and inspect the flood dataset.
#   2. Prepare a chronological train-test split.
#   3. Apply a one-day purge gap.
#   4. Validate next-day target alignment.
#   5. Prepare features and target variables for ML.
# ============================================================

# Step 1: Import the required library
import pandas as pd


# Step 2: Define the dataset file path
DATASET_PATH = "data/sample_preview.csv"


# Step 3: Load the dataset
data = pd.read_csv(DATASET_PATH)


# Step 4: Display basic dataset information
print("\nDataset Overview")
print("================")
print("Dataset Shape:", data.shape)


# Step 5: Display the first five records
print("\nDataset Preview")
print("----------------")
print(data.head())


# Step 6: Inspect column data types and dataset structure
print("\nDataset Information")
print("-------------------")
data.info()


# Step 7: Check missing values
print("\nMissing Values")
print("--------------")
print(data.isnull().sum())


# Step 8: Convert the date column into datetime format
data["date"] = pd.to_datetime(data["date"])


# Step 9: Sort records chronologically by date and monitoring node
data = data.sort_values(
    ["date", "node_id"]
).reset_index(drop=True)


# Step 10: Identify all unique dates in chronological order
unique_dates = sorted(data["date"].unique())

print("\nUnique Dates:", len(unique_dates))


# Step 11: Calculate the chronological split boundary
split_index = int(len(unique_dates) * 0.8)


# Step 12: Reserve one date as a purge gap
# This gap accounts for the one-day prediction horizon.
gap = 1
train_end_index = split_index - gap

if train_end_index <= 0 or split_index >= len(unique_dates):
    raise ValueError("Not enough dates to create the chronological split.")

    
# Step 13: Separate training, gap, and testing dates
train_dates = unique_dates[:train_end_index]
gap_dates = unique_dates[train_end_index:split_index]
test_dates = unique_dates[split_index:]


# Step 14: Create the training and testing datasets
train_data = data[
    data["date"].isin(train_dates)
].copy()

test_data = data[
    data["date"].isin(test_dates)
].copy()


# Step 15: Display the purged date gap
print("\nPurged Date Gap")
print("----------------")
print([
    pd.Timestamp(date).strftime("%Y-%m-%d")
    for date in gap_dates
])


# Step 16: Display chronological split information
print("\nChronological Data Split")
print("========================")

print(
    "Training Date Range:",
    train_data["date"].min().date(),
    "to",
    train_data["date"].max().date()
)

print(
    "Testing Date Range:",
    test_data["date"].min().date(),
    "to",
    test_data["date"].max().date()
)

print("Training Rows:", len(train_data))
print("Testing Rows:", len(test_data))


# Step 17: Inspect records around the training boundary
print("\nTraining Boundary Records")
print("-------------------------")

print(
    train_data[
        ["node_id", "date", "flood_state", "target_flood_1d"]
    ].tail(4)
)


# Step 18: Inspect records around the testing boundary
print("\nTesting Boundary Records")
print("------------------------")

print(
    test_data[
        ["node_id", "date", "flood_state", "target_flood_1d"]
    ].head(4)
)


# Step 19: Check for overlapping dates between training and testing
date_overlap = set(train_dates).intersection(set(test_dates))

print("\nTemporal Overlap Check")
print("----------------------")
print("Overlapping Dates:", len(date_overlap))

if date_overlap:
    raise ValueError("Temporal overlap detected between training and testing.")

print("PASS: No overlapping dates.")


# Step 20: Verify that the training and testing periods are separated
if train_data["date"].max() >= test_data["date"].min():
    raise ValueError("Training and testing periods are not properly separated.")

print("PASS: Training data comes before testing data.")


# Step 21: Identify the next available date and flood state
# The shift operation is performed separately for each monitoring node.
data["next_date"] = (
    data.groupby("node_id")["date"].shift(-1)
)

data["next_day_flood_state"] = (
    data.groupby("node_id")["flood_state"].shift(-1)
)


# Step 22: Keep records with an observation exactly one calendar day later
expected_next_date = data["date"] + pd.Timedelta(days=1)

alignment_data = data[
    data["next_date"] == expected_next_date
].copy()


# Step 23: Compare the target with the following day's flood state
alignment_data["target_matches_next_day"] = (
    alignment_data["target_flood_1d"]
    == alignment_data["next_day_flood_state"]
)


# Step 24: Display next-day target alignment results
print("\nNext-Day Target Alignment Check")
print("================================")

print("Records Compared:", len(alignment_data))

matching_records = alignment_data[
    "target_matches_next_day"
].sum()

mismatching_records = (
    ~alignment_data["target_matches_next_day"]
).sum()

print("Matching Records:", matching_records)
print("Mismatching Records:", mismatching_records)

if mismatching_records > 0:
    print("\nMismatched Records:")

    print(
        alignment_data.loc[
            ~alignment_data["target_matches_next_day"],
            [
                "node_id",
                "date",
                "target_flood_1d",
                "next_day_flood_state"
            ]
        ]
    )

    raise ValueError("Next-day target alignment validation failed.")

print("PASS: All compared targets match the next day's flood state.")


# Step 25: Define the input features used by the ML model
FEATURE_COLUMNS = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]


# Step 26: Validate required feature and target columns
required_columns = FEATURE_COLUMNS + [
    "target_flood_1d"
]

missing_columns = [
    column for column in required_columns
    if column not in data.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns are missing: {missing_columns}"
    )


# Step 27: Prepare training features and target
X_train = train_data[FEATURE_COLUMNS].copy()
y_train = train_data["target_flood_1d"].astype(int)


# Step 28: Prepare testing features and target
X_test = test_data[FEATURE_COLUMNS].copy()
y_test = test_data["target_flood_1d"].astype(int)


# Step 29: Display prepared ML dataset dimensions
print("\nML Dataset Preparation")
print("======================")

print("X_train Shape:", X_train.shape)
print("y_train Shape:", y_train.shape)

print("X_test Shape:", X_test.shape)
print("y_test Shape:", y_test.shape)


# Step 30: Display training target distribution
print("\nTraining Target Distribution")
print("----------------------------")
print(y_train.value_counts().sort_index())


# Step 31: Display testing target distribution
print("\nTesting Target Distribution")
print("---------------------------")
print(y_test.value_counts().sort_index())


# Step 32: Display final dataset preparation summary
print("\nDay 29 Dataset Preparation Summary")
print("===================================")

print("Total Dataset Rows:", len(data))
print("Training Rows:", len(X_train))
print("Testing Rows:", len(X_test))
print("Number of Features:", len(FEATURE_COLUMNS))
print("Purge Gap Dates:", len(gap_dates))

print("\nDay 29 dataset preparation completed successfully.")
