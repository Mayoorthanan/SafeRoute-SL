# ============================================================
# Day 33 - Temporal Model Training
# Step 1: Reuse the validated Day 32 datasets
# ============================================================

# Import the prepared datasets from Day 32.
from day32_temporal_split import (
    X_train,
    y_train,
    X_test,
    y_test,
    train_metadata,
    test_metadata
)

# Display dataset information.
print("\nDay 33 - Temporal Training Preparation")
print("=======================================")

print("Training Features:", X_train.shape)
print("Training Targets:", y_train.shape)

print("Testing Features:", X_test.shape)
print("Testing Targets:", y_test.shape)

print("\nTraining Date Range:")
print(train_metadata["date"].min(), "to", train_metadata["date"].max())

print("\nTesting Date Range:")
print(test_metadata["date"].min(), "to", test_metadata["date"].max())


# ============================================================
# Step 2: Train the Random Forest model
# ============================================================

from sklearn.ensemble import RandomForestClassifier

# Initialize the Random Forest model.
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=2,
    class_weight="balanced",
    random_state=42
)

# Train the model using training data only.
model.fit(X_train, y_train)

print("\nTemporal Model Training")
print("=======================")

print("Model:", type(model).__name__)
print("Training Records:", len(X_train))
print("Features Used:", list(X_train.columns))
print("Model Training Completed Successfully.")

# ============================================================
# Step 3: Generate predictions on unseen testing data
# ============================================================

# Predict flood classes using the trained model.
y_pred = model.predict(X_test)

# Predict flood probabilities.
y_pred_proba = model.predict_proba(X_test)[:, 1]

print("\nTemporal Model Predictions")
print("==========================")

print("Actual Labels:", y_test.tolist())
print("Predicted Labels:", y_pred.tolist())

print("\nPredicted Flood Probabilities")
print("=============================")

print(y_pred_proba)

print("\nTotal Predictions:", len(y_pred))

# ============================================================
# Step 4: Evaluate temporal model predictions
# ============================================================

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score
)

# Calculate the confusion matrix.
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

# Calculate accuracy.
accuracy = accuracy_score(y_test, y_pred)

print("\nTemporal Model Evaluation")
print("=========================")

print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        labels=[0, 1],
        target_names=["No Flood", "Flood"],
        zero_division=0
    )
)

print("Accuracy:", accuracy)

# ============================================================
# Step 5: Save the trained temporal model
# ============================================================

import joblib
from pathlib import Path

# Define the model output directory.
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Define the model file path.
MODEL_PATH = MODEL_DIR / "temporal_flood_model_dev.joblib"

# Save the trained model.
joblib.dump(model, MODEL_PATH)

print("\nTemporal Model Persistence")
print("===========================")

print("Model Saved:", MODEL_PATH)
print("File Exists:", MODEL_PATH.exists())
print("File Size:", MODEL_PATH.stat().st_size, "bytes")

# ============================================================
# Step 6: Reload and verify the saved model
# ============================================================

# Load the saved model from disk.
loaded_model = joblib.load(MODEL_PATH)

# Generate predictions using the reloaded model.
reloaded_predictions = loaded_model.predict(X_test)

# Compare predictions before and after reloading.
predictions_match = (
    y_pred == reloaded_predictions
).all()

print("\nSaved Model Verification")
print("========================")

print("Model Reloaded:", loaded_model is not None)
print("Original Predictions:", y_pred.tolist())
print("Reloaded Predictions:", reloaded_predictions.tolist())
print("Predictions Match:", predictions_match)

