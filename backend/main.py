
from fastapi import FastAPI
import joblib
from pathlib import Path
from pydantic import BaseModel
from pydantic import BaseModel, Field
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import logging
import json

# Configure application logging.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Create a logger for this module.
logger = logging.getLogger(__name__)

# ============================================================
# Create the FastAPI application
# ============================================================

# FastAPI is used to create the backend API.
# It allows other applications to communicate with our ML model.
app = FastAPI(
    title="SafeRoute-SL API",
    description="AI-Powered Flood-Aware Route Intelligence",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# Load the trained machine learning model
# ============================================================

# Define the location of the saved machine learning model.
BASE_DIR = Path(__file__).resolve().parent.parent
# Load station metadata from the configuration file.
STATIONS_PATH = BASE_DIR / "config" / "stations.json"

try:
    with STATIONS_PATH.open("r", encoding="utf-8") as file:
        stations_config = json.load(file)

    stations = stations_config["stations"]

    if not isinstance(stations, list):
        raise ValueError("Station configuration must contain a list.")

    logger.info("Station metadata loaded: %s stations", len(stations))

except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError):
    logger.exception("Failed to load station metadata.")
    raise

MODEL_PATH = BASE_DIR / "models" / "temporal_flood_model_dev.joblib"

# Load the trained model into memory using joblib.
# This allows us to use the model for making new predictions.
try:
    # Attempt to load the model
    model = joblib.load(MODEL_PATH)
    logger.info("Model loaded successfully.")

except FileNotFoundError:
    # Handle missing model file
    logger.exception("Model file not found.")
    raise

except Exception as error:
    # Handle other loading errors
    logger.exception("Unexpected model loading error.")
    raise

# Verify that the model has been loaded successfully.
logger.info("Model loaded: %s", model is not None)

# Display the number of input features expected by the model.
logger.info("Expected features: %s", model.n_features_in_)

# Display the exact feature names used during model training.
# These names help us provide input data in the correct format.
logger.info("Feature names: %s", list(model.feature_names_in_))


# ============================================================
# Define the input data structure
# ============================================================

# BaseModel is used to define and validate incoming API data.
# Field allows us to apply additional validation rules to each input.
class FloodPredictionInput(BaseModel):

    # Daily precipitation amount.
    # The value must be greater than or equal to zero.
    # Infinite and NaN values are not allowed.
    precipitation_sum: float = Field(ge=0, allow_inf_nan=False)

    # Total precipitation accumulated over the previous seven days.
    # Negative and invalid numerical values are not allowed.
    precip_sum_7d: float = Field(ge=0, allow_inf_nan=False)

    # Top-layer soil wetness value.
    # Infinite and NaN values are not allowed.
    soil_wet_top: float = Field(allow_inf_nan=False)

    # River discharge value.
    # The value cannot be negative or an invalid number.
    discharge: float = Field(ge=0, allow_inf_nan=False)

    # Discharge percentile value.
    # The value must be between 0 and 1.
    discharge_pctl: float = Field(ge=0, le=1, allow_inf_nan=False)


# ============================================================
# Health Check Endpoint
# ============================================================

# GET endpoint used to check whether the backend API is running.
@app.get("/health")
def health_check():

    # Return the current backend health status.
    return {
        "status": "healthy",
        "project": "SafeRoute-SL"
    }

# Return all available monitoring station metadata.
@app.get("/stations")
def get_stations():

    return {
        "total_stations": len(stations),
        "stations": stations
    }
# ============================================================
# Flood Prediction Endpoint
# ============================================================

# POST endpoint used to receive input data and predict flood conditions.
@app.post("/predict")
def predict_flood(data: FloodPredictionInput):

    # Arrange the incoming input features into a Pandas DataFrame.
    # The feature names must match the names used during model training.
    # This ensures that the model receives the correct input structure.
    input_data = pd.DataFrame([{
        "precipitation_sum": data.precipitation_sum,
        "precip_sum_7d": data.precip_sum_7d,
        "soil_wet_top": data.soil_wet_top,
        "discharge": data.discharge,
        "discharge_pctl": data.discharge_pctl
    }]) 

    # Generate the flood prediction using the trained model.
    # The output is converted into an integer (0 or 1).
    try:
        prediction = int(model.predict(input_data)[0])
        # Calculate the probability of a flood.
        # predict_proba() returns probabilities for both classes.
        # Index [1] represents the probability of the flood class (1).
        # Convert the probability into a regular Python float.
        flood_probability = float(model.predict_proba(input_data)[0][1])

    except Exception as error:
        logger.exception("Prediction failed.")

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred during prediction."
        )

    logger.info("Flood prediction completed successfully.")

    # Return the prediction result as a JSON response.
    # prediction: 0 means No Flood, 1 means Flood.
    # flood_probability represents the probability as a decimal.
    # flood_probability_percent represents the same probability as a percentage.
    return {
    "prediction": prediction,
    "status": "Flood" if prediction == 1 else "No Flood",
    "flood_probability": round(flood_probability, 4),
    "flood_probability_percent": round(
        flood_probability * 100, 2
    )
}
