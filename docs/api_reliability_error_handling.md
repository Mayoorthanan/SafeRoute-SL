# API Reliability and Error Handling

## 1. Overview

This document describes the reliability improvements,
error handling mechanisms, and logging system implemented
in the SafeRoute-SL FastAPI backend.

The main objectives are:

- Handle model loading failures.
- Handle prediction errors safely.
- Maintain structured application logs.
- Prevent internal error details from being exposed to API clients.
- Verify that existing API functionality still works.

## 2. Robust Model Path

The model path is defined using Python's `pathlib` module.

```python
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "temporal_flood_model_dev.joblib"
```

## 3. Model Loading Error Handling

The model loading process is protected using a try-except block.

Two types of errors are handled:

- `FileNotFoundError`: Occurs when the trained model file is missing.
- General `Exception`: Handles unexpected errors during model loading.

The `logger.exception()` method records the error message along with the traceback.

The `raise` statement re-raises the exception and prevents the application from starting without a properly loaded model.

This ensures that the backend does not silently continue without its required model.

## 4. Prediction Error Handling

The prediction process is protected using a try-except block.

Both `model.predict()` and `model.predict_proba()` are executed inside the try block.

If an unexpected error occurs:

- `logger.exception()` records the error and traceback on the server.
- `HTTPException` returns an HTTP 500 Internal Server Error.
- A generic error message is sent to the API client instead of exposing internal implementation details.

Example response:

```json
{
    "detail": "An internal error occurred during prediction."
}
```

## 5. Logging Configuration

Python's built-in `logging` module is used to maintain application logs.

The logging system is configured with:

- **Log Level:** INFO
- **Log Format:** Timestamp, severity level, and message.

Two main logging methods are used:

- `logger.info()`: Records normal application events, such as successful model loading and predictions.
- `logger.exception()`: Records errors along with their traceback.

Example log output:

```text
2026-12-29 09:37:29,162 - INFO - Flood prediction completed successfully.
```
## 6. API Regression Test Results

The existing API endpoints were tested after implementing the reliability improvements.

| Test | Expected Result | Actual Result |
|---|---|---|
| GET `/health` | HTTP 200 | Passed |
| Valid POST `/predict` | HTTP 200 | Passed |
| Invalid `discharge_pctl` value (1.5) | HTTP 422 | Passed |
| Prediction success logging | INFO log generated | Passed |

### Test Observations

- The health endpoint responds successfully.
- Valid prediction requests are processed successfully.
- Invalid input is rejected by Pydantic validation.
- Successful predictions generate application log messages.

**Note:** The HTTP 500 prediction error-handling branch and model-loading failure branches were implemented but not directly tested.

## 7. Limitations

The current API is a development prototype and has several limitations.

- The model was trained using a small preview dataset containing only 32 records.
- The temporal test set contains only 8 records.
- The model achieved 75% accuracy and 50% flood recall on this small test set.
- Feature publication and availability timestamps remain unverified.
- Flood labels are based on discharge thresholds and do not represent verified road-level inundation.

Therefore, the current model should not be considered production-ready or used as a guarantee of real-world flood or road safety.

Further validation using the complete dataset and reliable real-world flood observations is required.