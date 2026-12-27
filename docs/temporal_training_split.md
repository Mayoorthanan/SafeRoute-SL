# Day 32 – Temporal Training Dataset Preparation

## Objective

Prepare chronological training and testing datasets for SafeRoute-SL while preventing temporal overlap and preserving prediction-time feature separation.

## Dataset Summary

- Total records: 32
- Monitoring nodes: 2
- Unique dates: 16
- Duplicate node-date records: 0

## Temporal Split Strategy

A global date-based split was applied across all monitoring nodes.

| Split    | Date Range      | Records |
| -------- | --------------- | ------: |
| Training | May 10–20, 2016 |      22 |
| Purge    | May 21, 2016    |       2 |
| Testing  | May 22–25, 2016 |       8 |

## Model Inputs

Five approved features:

- precipitation_sum
- precip_sum_7d
- soil_wet_top
- discharge
- discharge_pctl

Target: `target_flood_1d`

Node ID and observation date are preserved separately as metadata.

## Validation Results

- No date overlap: PASS
- Training before purge: PASS
- Purge before testing: PASS
- One split per date: PASS
- Single purge date: PASS
- Approved features only: PASS
- Target excluded from features: PASS
- No missing values: PASS
- Feature and target row counts match: PASS
- Metadata separated: PASS
- Chronological order preserved: PASS

## Dataset Shapes

- X_train: (22, 5)
- y_train: (22,)
- X_test: (8, 5)
- y_test: (8,)

## Limitations

The current sample contains only 32 records from two monitoring nodes. These results validate the dataset preparation pipeline, not production-level model performance.

Feature source publication and availability timestamps remain unverified. The flood labels represent the available discharge-based flood classification, not verified road-level inundation.

## Conclusion

The chronological training and testing datasets were prepared successfully with a one-date purge gap and passed all integrity checks.
