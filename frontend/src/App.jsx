import { useEffect, useState } from "react";
import MapView from "./components/MapView";
import "./App.css";

function App() {
  const [backendStatus, setBackendStatus] = useState("Checking...");
  const [predictionInput, setPredictionInput] = useState({
    precipitation_sum: 25,
    precip_sum_7d: 120,
    soil_wet_top: 0.35,
    discharge: 180,
    discharge_pctl: 0.65,
  });

  const [predictionResult, setPredictionResult] = useState(null);
  const [predictionLoading, setPredictionLoading] = useState(false);
  const [predictionError, setPredictionError] = useState("");
  const [startLocation, setStartLocation] = useState("Colombo");
  const [destinationLocation, setDestinationLocation] = useState("Kandy");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/health")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Backend connection failed");
        }

        return response.json();
      })
      .then((data) => {
        setBackendStatus(data.status);
      })
      .catch(() => {
        setBackendStatus("Offline");
      });
  }, []);

  const handlePrediction = async () => {
    setPredictionLoading(true);
    setPredictionError("");
    setPredictionResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(predictionInput),
      });

      if (!response.ok) {
        throw new Error("Prediction request failed");
      }

      const data = await response.json();

      setPredictionResult(data);
    } catch (error) {
      setPredictionError(error.message);
    } finally {
      setPredictionLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="dashboard-header">
        <div className="dashboard-title">
          <h1>SafeRoute-SL</h1>
          <p>AI-Powered Flood-Aware Route Intelligence</p>
        </div>

        <div className={`status ${backendStatus}`}>
          Backend: {backendStatus}
        </div>
      </header>

      <main>
        <div className="summary-grid">
          <div className="summary-card stations-card">
            <p>Monitoring Stations</p>
            <h2>02</h2>
          </div>

          <div className="summary-card active-card">
            <p>Active Stations</p>
            <h2>02</h2>
          </div>

          <div className="summary-card alerts-card">
            <p>Flood Alerts</p>
            <h2>00</h2>
          </div>
        </div>
        <section className="route-card">
          <h2>Route Planning</h2>
          <p>Select your starting point and destination.</p>

          <div className="route-form">
            <label>
              Starting Location
              <select
                value={startLocation}
                onChange={(event) => setStartLocation(event.target.value)}
              >
                <option value="Colombo">Colombo</option>
                <option value="Kandy">Kandy</option>
              </select>
            </label>

            <label>
              Destination
              <select
                value={destinationLocation}
                onChange={(event) => setDestinationLocation(event.target.value)}
              >
                <option value="Colombo">Colombo</option>
                <option value="Kandy">Kandy</option>
              </select>
            </label>
          </div>
        </section>

        <section className="map-card">
          <h2>Sri Lanka Monitoring Map</h2>

          <MapView
            startLocation={startLocation}
            destinationLocation={destinationLocation}
          />
        </section>

        <section className="prediction-card">
          <h2>Flood Prediction</h2>
          <p>Enter environmental data to predict flood conditions.</p>

          <div className="prediction-form">
            <label>
              Daily Precipitation (mm)
              <input
                type="number"
                value={predictionInput.precipitation_sum}
                onChange={(event) =>
                  setPredictionInput({
                    ...predictionInput,
                    precipitation_sum: Number(event.target.value),
                  })
                }
              />
            </label>

            <label>
              7-Day Precipitation (mm)
              <input
                type="number"
                value={predictionInput.precip_sum_7d}
                onChange={(event) =>
                  setPredictionInput({
                    ...predictionInput,
                    precip_sum_7d: Number(event.target.value),
                  })
                }
              />
            </label>

            <label>
              Soil Moisture
              <input
                type="number"
                step="0.01"
                value={predictionInput.soil_wet_top}
                onChange={(event) =>
                  setPredictionInput({
                    ...predictionInput,
                    soil_wet_top: Number(event.target.value),
                  })
                }
              />
            </label>

            <label>
              Discharge
              <input
                type="number"
                value={predictionInput.discharge}
                onChange={(event) =>
                  setPredictionInput({
                    ...predictionInput,
                    discharge: Number(event.target.value),
                  })
                }
              />
            </label>

            <label>
              Discharge Percentile (0–1)
              <input
                type="number"
                min="0"
                max="1"
                step="0.01"
                value={predictionInput.discharge_pctl}
                onChange={(event) =>
                  setPredictionInput({
                    ...predictionInput,
                    discharge_pctl: Number(event.target.value),
                  })
                }
              />
            </label>
          </div>

          <button onClick={handlePrediction} disabled={predictionLoading}>
            {predictionLoading ? "Predicting..." : "Predict Flood"}
          </button>

          {predictionError && (
            <p className="prediction-error">{predictionError}</p>
          )}

          {predictionResult && (
            <div
              className={`prediction-result ${
                predictionResult.status === "No Flood" ? "no-flood" : "flood"
              }`}
            >
              <h3>Prediction Result</h3>
              <p>Status: {predictionResult.status}</p>
              <p>
                Flood Probability:{" "}
                {(predictionResult.flood_probability * 100).toFixed(2)}%
              </p>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
