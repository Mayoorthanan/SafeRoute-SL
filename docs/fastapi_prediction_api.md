

# SafeRoute-SL – FastAPI Prediction API

## 1. Overview

The SafeRoute-SL FastAPI Prediction API exposes the trained flood prediction model through REST API endpoints.

It accepts five numerical weather and hydrological features and returns a flood prediction along with its estimated flood probability.

## 2. Technologies Used

- **Python** – Backend programming language
- **FastAPI** – REST API development
- **Uvicorn** – ASGI server
- **Pydantic** – Input validation
- **Pandas** – Model input preparation
- **Joblib** – Loading the trained model
- **Scikit-learn** – Machine learning model

## 3. Model Loading

The API loads the trained Random Forest model from:

`models/temporal_flood_model_dev.joblib`

The model expects five features in the following order:

1. `precipitation_sum`
2. `precip_sum_7d`
3. `soil_wet_top`
4. `discharge`
5. `discharge_pctl`

The model artifact is stored locally and excluded from Git tracking.

## 4. API Endpoints

### GET /health

Checks whether the API is running.

**Successful response (200):**

```json
{
  "status": "healthy",
  "project": "SafeRoute-SL"
}
```

### POST /predict

Accepts five input features and returns the model's flood prediction.

**Example request:**

```json
{
  "precipitation_sum": 25,
  "precip_sum_7d": 120,
  "soil_wet_top": 0.35,
  "discharge": 180,
  "discharge_pctl": 0.75
}
```

## 5. Input Validation

Pydantic validates incoming request data before model prediction.

| Feature | Validation |
|---|---|
| precipitation_sum | Must be ≥ 0 |
| precip_sum_7d | Must be ≥ 0 |
| soil_wet_top | Must be a finite number |
| discharge | Must be ≥ 0 |
| discharge_pctl | Must be between 0 and 1 |

All five fields are required. NaN and infinite values are rejected.

Invalid requests return HTTP **422 Unprocessable Content**.

## 6. API Response

A successful prediction returns:

```json
{
  "prediction": 0,
  "status": "No Flood",
  "flood_probability": 0.0788,
  "flood_probability_percent": 7.88
}
```

Response fields:

- `prediction`: Predicted class (0 or 1).
- `status`: Predicted class label (`Flood` or `No Flood`).
- `flood_probability`: Model-estimated probability of class 1.
- `flood_probability_percent`: Probability expressed as a percentage.

## 7. Testing Results

| Test | Input / Action | Expected Result | Actual Result |
|---|---|---|---|
| Health check | GET /health | 200 | Passed |
| Valid prediction | All five valid features | 200 | Passed |
| Missing input | Required field omitted | 422 | Passed |
| Invalid percentile | `discharge_pctl = 1.5` | 422 | Passed |

The API successfully returned a prediction for valid input and rejected invalid input.

## 8. Limitations

- The current model was trained using a small preview dataset containing only 32 records.
- The temporal test set contains only 8 records, so the reported performance is preliminary.
- The model achieved 75% accuracy and 50% flood recall on this small test set.
- Feature publication and availability timestamps have not yet been verified.
- Flood labels are based on discharge thresholds and do not represent verified road-level flood inundation.
- The returned probability is a model estimate, not a calibrated real-world flood risk guarantee.
- The current API is a development implementation and requires validation using the complete dataset and real-world observations before production use.

