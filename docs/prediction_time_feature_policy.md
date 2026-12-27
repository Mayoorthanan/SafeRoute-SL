# Day 31 - Prediction-Time Feature Engineering

## Objective

Build a prediction dataset that uses previous-day observations
to predict the flood state on the prediction issue date.

## 1. Prediction Policy

Selected policy: Option B - Previous-Day Observations.

For a prediction issued at the start of day `t`:

- Feature observations belong to day `t-1`.
- Prediction issue date is day `t`.
- Target date is day `t`.

## 2. Approved Model Features

The following five numerical features are used:

1. precipitation_sum
2. precip_sum_7d
3. soil_wet_top
4. discharge
5. discharge_pctl

## 3. Dataset Validation

The pipeline checks:

- Feature observation date precedes prediction issue date.
- Feature observation is exactly one day before prediction.
- Target date matches prediction issue date.
- Required features are not missing.
- Target values are not missing.
- Each monitoring node has a unique prediction issue date.

## 4. Dataset Separation

The final dataset contains:

- X: Five approved model input features.
- y: Target flood labels.
- prediction_metadata: Node ID and prediction timeline dates.

Metadata and target labels are excluded from model inputs.

## 5. Preview Dataset Results

- Original records: 32
- Valid prediction records: 32
- Rejected records: 0
- Model input shape: (32, 5)
- Target shape: (32,)
- Metadata shape: (32, 4)
- Integrity checks: 5/5 passed

## 6. Limitations

The current preview dataset contains only 32 records
from two monitoring nodes.

Date-level validation does not prove that source observations
were published and accessible before the prediction issue time.

Actual feature publication and availability timestamps
remain unverified.

These results do not establish production readiness
or real road-level flood prediction capability.
