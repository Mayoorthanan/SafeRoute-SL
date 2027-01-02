
from pathlib import Path
from datetime import datetime
import pandas as pd
import json
import math
import shutil


# --------------------------------------------------
# 1. Define project and source paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SOURCE_FILE = (
    PROJECT_ROOT.parent
    / "Srilanka-Flood-Data-Set-Creation"
    / "data"
    / "processed"
    / "nodes_meta.csv"
)

OUTPUT_FILE = PROJECT_ROOT / "config" / "stations.json"


# --------------------------------------------------
# 2. Load source metadata
# --------------------------------------------------

if not SOURCE_FILE.exists():
    raise FileNotFoundError(
        f"Source metadata file not found: {SOURCE_FILE}"
    )

stations_df = pd.read_csv(SOURCE_FILE)

print("Metadata loaded successfully!")
print("Total stations:", len(stations_df))


# --------------------------------------------------
# 3. Validate required columns
# --------------------------------------------------

required_columns = [
    "node_id",
    "name",
    "basin",
    "snap_lat",
    "snap_lon",
    "elevation_m",
    "position",
    "downstream_of",
    "zone",
]

missing_columns = [
    column
    for column in required_columns
    if column not in stations_df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

print("Required columns validation: PASSED")


# --------------------------------------------------
# 4. Validate station IDs
# --------------------------------------------------

if stations_df["node_id"].isna().any():
    raise ValueError("Missing station IDs found.")

stations_df["node_id"] = (
    stations_df["node_id"].astype(str).str.strip()
)

if (stations_df["node_id"] == "").any():
    raise ValueError("Empty station IDs found.")

duplicate_ids = stations_df[
    stations_df["node_id"].duplicated()
]

if not duplicate_ids.empty:
    raise ValueError(
        "Duplicate station IDs found: "
        f"{duplicate_ids['node_id'].tolist()}"
    )

print("Unique station ID validation: PASSED")


# --------------------------------------------------
# 5. Validate station names and basins
# --------------------------------------------------

for column in ["name", "basin"]:
    if stations_df[column].isna().any():
        raise ValueError(
            f"Missing values found in {column}."
        )

    stations_df[column] = (
        stations_df[column].astype(str).str.strip()
    )

    if (stations_df[column] == "").any():
        raise ValueError(
            f"Empty values found in {column}."
        )

print("Station name and basin validation: PASSED")


# --------------------------------------------------
# 6. Validate coordinates and elevation
# --------------------------------------------------

numeric_columns = [
    "snap_lat",
    "snap_lon",
    "elevation_m",
]

for column in numeric_columns:
    stations_df[column] = pd.to_numeric(
        stations_df[column],
        errors="coerce"
    )

invalid_values = stations_df[
    stations_df[numeric_columns].isna().any(axis=1)
]

if not invalid_values.empty:
    raise ValueError(
        "Missing or non-numeric coordinate/elevation values:\n"
        f"{invalid_values[['node_id'] + numeric_columns]}"
    )

# Check that all numeric values are finite
for column in numeric_columns:
    if not stations_df[column].map(
        lambda value: math.isfinite(float(value))
    ).all():
        raise ValueError(
            f"Non-finite values found in {column}."
        )

invalid_coordinates = stations_df[
    ~stations_df["snap_lat"].between(-90, 90)
    | ~stations_df["snap_lon"].between(-180, 180)
]

if not invalid_coordinates.empty:
    raise ValueError(
        "Invalid geographical coordinates found:\n"
        f"{invalid_coordinates[['node_id', 'snap_lat', 'snap_lon']]}"
    )

print("Coordinate and elevation validation: PASSED")


# --------------------------------------------------
# 7. Convert source metadata into station records
# --------------------------------------------------

def clean_value(value):
    """Convert missing Pandas values into JSON-compatible values."""
    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        return value.item()

    return value


station_records = []

for _, row in stations_df.iterrows():

    station = {
        "node_id": row["node_id"],
        "station_name": row["name"],
        "basin": row["basin"],

        # Use source-provided snapped coordinates
        "latitude": float(row["snap_lat"]),
        "longitude": float(row["snap_lon"]),

        "elevation_m": float(row["elevation_m"]),

        # Preserve additional source metadata
        "position": clean_value(row["position"]),
        "downstream_of": clean_value(row["downstream_of"]),
        "zone": clean_value(row["zone"]),

        "source_latitude": clean_value(row["lat"]),
        "source_longitude": clean_value(row["lon"]),

        "mapping_status": "verified_from_source_metadata",
    }

    station_records.append(station)

print("Station records generated:", len(station_records))


# --------------------------------------------------
# 8. Build the final configuration
# --------------------------------------------------

stations_config = {
    "coordinate_source": (
        "Srilanka-Flood-Data-Set-Creation/"
        "data/processed/nodes_meta.csv"
    ),
    "coordinate_field": "snap_lat, snap_lon",
    "stations": station_records,
}


# --------------------------------------------------
# 9. Create output directory
# --------------------------------------------------

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)


# --------------------------------------------------
# 10. Backup existing configuration
# --------------------------------------------------

if OUTPUT_FILE.exists():

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = OUTPUT_FILE.with_name(
        f"stations_backup_{timestamp}.json"
    )

    shutil.copy2(OUTPUT_FILE, backup_file)

    print("Existing configuration backed up:")
    print(backup_file)


# --------------------------------------------------
# 11. Save generated configuration
# --------------------------------------------------

with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    json.dump(
        stations_config,
        file,
        indent=2,
        ensure_ascii=False,
        allow_nan=False,
    )

    file.write("\n")

print("Station configuration generated successfully!")


# --------------------------------------------------
# 12. Verify generated JSON
# --------------------------------------------------

with OUTPUT_FILE.open("r", encoding="utf-8") as file:
    verified_config = json.load(file)

verified_stations = verified_config["stations"]

if len(verified_stations) != len(stations_df):
    raise ValueError(
        "Generated station count does not match source metadata."
    )

generated_ids = [
    station["node_id"]
    for station in verified_stations
]

if len(generated_ids) != len(set(generated_ids)):
    raise ValueError(
        "Duplicate station IDs found in generated configuration."
    )

print("\nFinal verification: PASSED")
print("Total stations:", len(verified_stations))
print("Unique station IDs:", len(set(generated_ids)))
print("Output file:", OUTPUT_FILE)
