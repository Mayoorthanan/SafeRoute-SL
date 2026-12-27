# Day 33 – Temporal Model Training

## Objective

Train and evaluate a Random Forest model using the chronologically prepared datasets from Day 32.

## Training Configuration

- Algorithm: RandomForestClassifier
- Number of estimators: 200
- Maximum depth: 2
- Class weight: balanced
- Random state: 42

## Dataset

- Training records: 22
- Testing records: 8
- Input features: 5
- Purge date: May 21, 2016
- Training period: May 10–20, 2016
- Testing period: May 22–25, 2016

## Preliminary Evaluation

- Accuracy: 75%
- Flood precision: 100%
- Flood recall: 50%
- Flood F1-score: 0.67
- False negatives: 2
- False positives: 0

## Model Persistence

Saved model:
`models/temporal_flood_model_dev.joblib`

The saved model was successfully reloaded using joblib.

Original and reloaded predictions matched exactly.

## Limitations

The evaluation uses only 32 sample records, including 8 testing records. Therefore, these metrics are preliminary and cannot establish production-level performance.

Feature publication and availability timestamps remain unverified. The target represents discharge-based flood classification, not verified road-level inundation.

## Conclusion

The temporal Random Forest training, prediction, evaluation, and model persistence workflow completed successfully.
