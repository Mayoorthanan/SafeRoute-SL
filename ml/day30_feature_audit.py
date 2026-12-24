
# ============================================================
# Day 30 - SafeRoute-SL Feature Availability Audit
# Step 1: Inspect feature metadata and temporal information
# ============================================================

# Import the required library
import pandas as pd


# Define the dataset path
DATASET_PATH = "data/sample_preview.csv"


# Load the dataset
data = pd.read_csv(DATASET_PATH)


# Define the features used by the ML model
FEATURE_COLUMNS = [
    "precipitation_sum",
    "precip_sum_7d",
    "soil_wet_top",
    "discharge",
    "discharge_pctl"
]


# Display the dataset columns
print("\nAvailable Dataset Columns")
print("==========================")
print(data.columns.tolist())


# Display data types of the selected features
print("\nFeature Data Types")
print("==================")
print(data[FEATURE_COLUMNS].dtypes)


# Convert the date column into datetime format
data["date"] = pd.to_datetime(data["date"])


# Sort records by monitoring node and date
data = data.sort_values(
    ["node_id", "date"]
).reset_index(drop=True)


# Display the date range of the dataset
print("\nDataset Date Range")
print("==================")
print("Start Date:", data["date"].min())
print("End Date:", data["date"].max())


# Inspect feature values alongside target information
print("\nFeature and Target Timeline")
print("===========================")

print(
    data[
        [
            "node_id",
            "date",
            *FEATURE_COLUMNS,
            "flood_state",
            "target_flood_1d"
        ]
    ].head(10).to_string(index=False)
)


# Check whether the dataset contains feature availability metadata
availability_keywords = [
    "available_at",
    "published_at",
    "release_time",
    "observation_time",
    "forecast_issue_time",
    "data_timestamp"
]

print("\nFeature Availability Metadata Check")
print("===================================")

for keyword in availability_keywords:
    if keyword in data.columns:
        print(f"FOUND: {keyword}")
    else:
        print(f"NOT FOUND: {keyword}")


# Display the number of unique monitoring nodes
print("\nMonitoring Nodes")
print("================")
print(data["node_id"].nunique())

print(data["node_id"].unique())


# Display feature summary statistics
print("\nFeature Summary")
print("================")
print(data[FEATURE_COLUMNS].describe())


print("\nDay 30 - Step 2 completed.")


# ============================================================
# Step 3: Audit the existing temporal split labels
# ============================================================

print("\nExisting Temporal Split Audit")
print("=============================")

# Display the number of records in each original split
print("\nOriginal Split Distribution:")
print(data["split_temporal"].value_counts(dropna=False))

# Display date ranges for each original split
print("\nDate Range by Original Split:")

split_summary = (
    data.groupby("split_temporal")
    .agg(
        start_date=("date", "min"),
        end_date=("date", "max"),
        total_records=("date", "count"),
        unique_dates=("date", "nunique")
    )
)

print(split_summary)

# Check whether each date has a single split label
split_labels_per_date = (
    data.groupby("date")["split_temporal"].nunique()
)

mixed_split_dates = split_labels_per_date[
    split_labels_per_date > 1
]

print("\nDates with Multiple Split Labels:")
print(len(mixed_split_dates))

if len(mixed_split_dates) > 0:
    print(mixed_split_dates)
else:
    print("PASS: Each date has one original split label.")

# Display the original split labels for each date
print("\nOriginal Split Labels by Date:")

print(
    data[["date", "split_temporal"]]
    .drop_duplicates()
    .sort_values("date")
    .to_string(index=False)
)

print("\nStep 3 completed.")


# ============================================================
# Step 4: Create a feature availability audit report
# ============================================================

# Define the audit observations for each feature.
# These are based only on the metadata currently available.

feature_audit = [
    {
        "feature": "precipitation_sum",
        "evidence": "Daily rainfall value; release time unavailable",
        "status": "UNVERIFIED"
    },
    {
        "feature": "precip_sum_7d",
        "evidence": "Seven-day rainfall total; calculation details unavailable",
        "status": "UNVERIFIED"
    },
    {
        "feature": "soil_wet_top",
        "evidence": "Soil wetness value; observation time unavailable",
        "status": "UNVERIFIED"
    },
    {
        "feature": "discharge",
        "evidence": "River discharge value; measurement time unavailable",
        "status": "UNVERIFIED"
    },
    {
        "feature": "discharge_pctl",
        "evidence": "Discharge percentile; reference period unavailable",
        "status": "UNVERIFIED"
    }
]

# Convert the audit observations into a DataFrame
audit_report = pd.DataFrame(feature_audit)

# Display the audit report
print("\nFeature Availability Audit Report")
print("=================================")

print(audit_report.to_string(index=False))

# Count the features by audit status
print("\nAudit Status Summary")
print("====================")

print(audit_report["status"].value_counts())

print("\nStep 4 completed.")


# ============================================================
# Step 5: Audit the seven-day precipitation feature
# ============================================================

print("\nSeven-Day Precipitation Audit")
print("=============================")

# Sort records separately for each monitoring node
data = data.sort_values(
    ["node_id", "date"]
).copy()

# Calculate a rolling seven-day rainfall total
data["calculated_precip_7d"] = (
    data.groupby("node_id")["precipitation_sum"]
    .transform(
        lambda values: values.rolling(
            window=7,
            min_periods=7
        ).sum()
    )
)

# Compare the calculated values with the existing feature
data["precip_7d_difference"] = (
    data["precip_sum_7d"] - data["calculated_precip_7d"]
)

# Keep records where a complete seven-day window is available
comparison_data = data.dropna(
    subset=["calculated_precip_7d"]
).copy()

# Check whether the values match within a small tolerance
comparison_data["precip_7d_matches"] = (
    comparison_data["precip_7d_difference"].abs() < 0.01
)

# Display the comparison
print("\nSeven-Day Rainfall Comparison:")

print(
    comparison_data[
        [
            "node_id",
            "date",
            "precip_sum_7d",
            "calculated_precip_7d",
            "precip_7d_difference",
            "precip_7d_matches"
        ]
    ].to_string(index=False)
)

# Display the audit summary
print("\nComparison Summary")
print("------------------")

print("Comparable Records:", len(comparison_data))

print(
    "Matching Records:",
    comparison_data["precip_7d_matches"].sum()
)

print(
    "Mismatching Records:",
    (~comparison_data["precip_7d_matches"]).sum()
)

print(
    "Records Without a Complete Seven-Day Window:",
    len(data) - len(comparison_data)
)

print("\nStep 5 completed.")


# ============================================================
# Step 6: Build a structured feature audit summary
# ============================================================

print("\nFinal Feature Audit Summary")
print("===========================")

final_audit = pd.DataFrame([
    {
        "feature": "precipitation_sum",
        "calculation_status": "NOT_CHECKED",
        "availability_status": "UNVERIFIED"
    },
    {
        "feature": "precip_sum_7d",
        "calculation_status": "VERIFIED_ON_PREVIEW",
        "availability_status": "UNVERIFIED"
    },
    {
        "feature": "soil_wet_top",
        "calculation_status": "NOT_CHECKED",
        "availability_status": "UNVERIFIED"
    },
    {
        "feature": "discharge",
        "calculation_status": "NOT_CHECKED",
        "availability_status": "UNVERIFIED"
    },
    {
        "feature": "discharge_pctl",
        "calculation_status": "NOT_CHECKED",
        "availability_status": "UNVERIFIED"
    }
])

# Display the structured audit results
print(final_audit.to_string(index=False))

# Display calculation validation counts
print("\nCalculation Validation Counts")
print("------------------------------")

print(
    final_audit["calculation_status"].value_counts()
)

# Display operational availability counts
print("\nOperational Availability Counts")
print("--------------------------------")

print(
    final_audit["availability_status"].value_counts()
)

print("\nStep 6 completed.")

# ============================================================
# Step 7: Verify daily date continuity
# ============================================================

print("\nDaily Date Continuity Audit")
print("===========================")

# Check duplicate records for the same monitoring node and date.
duplicate_records = data.duplicated(
    subset=["node_id", "date"]
)

print("Duplicate Node-Date Records:", duplicate_records.sum())

# Calculate the number of days between consecutive records.
data = data.sort_values(
    ["node_id", "date"]
).copy()

data["days_between_records"] = (
    data.groupby("node_id")["date"]
    .diff()
    .dt.days
)

date_gaps = data[
    data["days_between_records"].notna()
    & (data["days_between_records"] != 1)
]

print("Non-Consecutive Date Gaps:", len(date_gaps))

if len(date_gaps) > 0:
    print("\nDate Gap Details:")
    print(
        date_gaps[
            ["node_id", "date", "days_between_records"]
        ].to_string(index=False)
    )
else:
    print("PASS: All consecutive records are one day apart.")

print("\nStep 7 completed.")