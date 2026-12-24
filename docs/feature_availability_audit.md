:::writing{variant="document" id="63021"}

# SafeRoute-SL – Feature Availability & Data Leakage Audit

**Day:** 30  
**Audit script:** `ml/day30_feature_audit.py`  
**Dataset:** `data/sample_preview.csv`

## 1. Audit Scope

This audit examines five input features used by the SafeRoute-SL flood prediction pipeline.

The purpose is to:

- Inspect feature metadata and temporal information.
- Check the existing temporal split labels.
- Validate the seven-day precipitation calculation.
- Verify date continuity and duplicate records.
- Identify potential feature availability and data leakage risks.

## 2. Dataset Overview

| Property              | Result                   |
| --------------------- | ------------------------ |
| Total records         | 32                       |
| Monitoring nodes      | 2                        |
| Date range            | 2016-05-10 to 2016-05-25 |
| Features audited      | 5                        |
| Original split labels | All train                |

## 3. Feature Availability Findings

| Feature           | Calculation status  | Availability status |
| ----------------- | ------------------- | ------------------- |
| precipitation_sum | Not checked         | Unverified          |
| precip_sum_7d     | Verified on preview | Unverified          |
| soil_wet_top      | Not checked         | Unverified          |
| discharge         | Not checked         | Unverified          |
| discharge_pctl    | Not checked         | Unverified          |

No feature publication, observation, or availability timestamps were found in the preview dataset.

Therefore, operational availability at prediction time cannot currently be established.

## 4. Seven-Day Precipitation Validation

The stored `precip_sum_7d` values were compared against a rolling sum of the current day's precipitation and the previous six records for each monitoring node.

| Result                                         | Count |
| ---------------------------------------------- | ----: |
| Comparable records                             |    20 |
| Matching records                               |    20 |
| Mismatching records                            |     0 |
| Records without a complete seven-record window |    12 |

The calculation matches on all 20 comparable preview records.

However, this does not establish whether the current day's rainfall was available at the actual prediction issue time.

## 5. Temporal Integrity Checks

- Duplicate node-date records: 0
- Non-consecutive date gaps: 0
- All consecutive records are one calendar day apart.
- The original `split_temporal` column labels all 32 records as `train`.
- The separate chronological split prepared in Day 29 must therefore be used instead of the original split labels.

## 6. Limitations

This audit uses only a 32-record preview dataset containing two monitoring nodes and 16 dates.

The audit does not establish:

- Real-world feature publication or observation times.
- Whether all features were available before prediction.
- The reference period used for `discharge_pctl`.
- Production-level absence of data leakage.
- General validity of the feature calculations across the full dataset.

## 7. Conclusion

The seven-day precipitation calculation matches the available preview records, and the date continuity and duplicate-record checks pass.

However, operational feature availability remains unverified for all five features.

Further validation requires source metadata, observation timestamps, publication timestamps, and a clearly defined prediction issue time.

**Audit status: STRUCTURAL CHECKS PASSED – OPERATIONAL AVAILABILITY UNVERIFIED**

:::
