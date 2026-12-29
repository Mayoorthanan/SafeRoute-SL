# Day 36 – React Frontend and Prediction Dashboard

## 1. Project Overview

SafeRoute-SL is an AI-powered flood-aware route intelligence project.

The frontend dashboard provides an interactive interface for:
- Viewing monitoring station locations on a map.
- Checking backend API connectivity.
- Entering environmental data.
- Receiving flood predictions from the trained ML model.

The frontend communicates with the FastAPI backend to obtain prediction results.

## 2. Frontend Technology Stack

The frontend was developed using:

- React – Building the user interface.
- Vite – Frontend development and build tool.
- JavaScript – Application logic.
- CSS – Dashboard styling and responsive layout.
- Leaflet – Interactive map functionality.
- React Leaflet – Integrating Leaflet maps with React.

## 3. Interactive Monitoring Map

An interactive Sri Lanka map was implemented using Leaflet and React Leaflet.

Features include:
- OpenStreetMap tile integration.
- Colombo and Kandy demo monitoring markers.
- Custom markers for station status.
- Green markers for active stations.
- Red markers for inactive stations.
- Popups displaying station information.
- Map zooming and panning.
- Automatic map bounds adjustment using `fitBounds()`.

**Note:** Colombo and Kandy markers are demonstration locations, not verified coordinates of the actual dataset monitoring nodes.

## 4. Dashboard Components

The dashboard contains:

- Project title and description.
- Backend connection status.
- Monitoring station summary.
- Active station summary.
- Flood alert summary.
- Interactive monitoring map.
- Flood prediction form.
- Prediction result display.

The station summary values are currently demonstration values and are not connected to live monitoring data.

## 5. Backend Health Integration

The React frontend checks backend availability using the FastAPI health endpoint.

Endpoint:

`GET http://127.0.0.1:8000/health`

React's `useEffect()` performs the health check when the application loads.

The dashboard displays:
- Healthy – Backend connection successful.
- Offline – Backend connection failed.
- Checking – Connection status is being checked.

## 6. Flood Prediction Integration

The frontend communicates with the FastAPI prediction endpoint.

Endpoint:

`POST http://127.0.0.1:8000/predict`

The prediction form accepts five environmental features:

1. `precipitation_sum`
2. `precip_sum_7d`
3. `soil_wet_top`
4. `discharge`
5. `discharge_pctl`

The application sends the input values as JSON using the Fetch API.

The backend processes the request using the trained Random Forest model and returns the prediction result.

The frontend displays:
- Prediction status.
- Flood probability as a percentage.
- Loading state while prediction is processing.
- Error message when a prediction request fails.

## 7. CORS Configuration

Cross-Origin Resource Sharing (CORS) was configured in the FastAPI backend.

The frontend development server runs on port `5173`, while the backend runs on port `8000`.

The following origins were allowed:

- `http://localhost:5173`
- `http://127.0.0.1:5173`

This allows the React frontend to communicate with the FastAPI backend during local development.

## 8. Frontend Testing

The following tests were completed:

| Test | Result |
|---|---|
| React application startup | Passed |
| Interactive Leaflet map | Passed |
| Station markers and popups | Passed |
| Map zoom and pan | Passed |
| Backend health integration | Passed |
| Flood prediction API integration | Passed |
| Prediction result display | Passed |
| ESLint validation | Passed |
| Production build | Passed |
| Responsive layout | Passed |

Production build command:

`npm run build`

Result: Successfully generated the production build using Vite.

## 9. Current Limitations

- Monitoring station locations are demonstration markers.
- Dashboard station counts are currently hardcoded.
- Prediction inputs are manually entered demonstration values.
- Live sensor data integration has not been implemented.
- The model was trained using a small 32-row preview dataset.
- Model predictions are experimental and are not suitable for operational flood warnings.
- The flood target is based on GloFAS discharge thresholds, not verified road-level inundation.
- Production deployment has not yet been completed.

## 10. Day 36 Outcome

Successfully developed a React-based frontend dashboard and integrated it with the FastAPI flood prediction backend.

The application now supports interactive map visualization, backend health monitoring, environmental data input, and ML-based flood prediction result display.

The frontend passed linting, production build, and responsive layout testing.