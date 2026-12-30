# Day 37 – Route Planning and Visualization

## 1. Overview

Day 37 focused on implementing route planning and visualization in the SafeRoute-SL frontend.

Users can select a starting location and destination, view both locations on an interactive map, and retrieve a driving route using the OSRM routing service.

The application displays the calculated route, estimated distance, and estimated travel duration.

## 2. Technologies Used

- React – Frontend user interface.
- React Leaflet – Interactive map integration.
- Leaflet – Map visualization and markers.
- OpenStreetMap – Map tiles.
- OSRM (Open Source Routing Machine) – Driving route calculation.
- JavaScript Fetch API – Communication with the routing service.

## 3. Location Selection and Map Markers

Two dropdown menus were implemented to select:

- Starting location
- Destination location

React state management is used to store the selected locations.

The application currently supports:

- Colombo – Latitude: 6.9271, Longitude: 79.8612
- Kandy – Latitude: 7.2906, Longitude: 80.6337

The selected locations are passed from `App.jsx` to `MapView.jsx` through React props.

Different marker colours are used to distinguish the starting location and destination.

- Green marker – Starting location.
- Red marker – Destination.

## 4. OSRM Routing API Integration

The OSRM public routing service is used to retrieve driving routes.

The application sends a GET request to the OSRM Route API using the selected locations' coordinates.

The request uses:

- `overview=full` – Requests the complete route geometry.
- `geometries=geojson` – Requests route geometry in GeoJSON format.

The Fetch API retrieves the routing response asynchronously.

The application checks the HTTP response and verifies that a route is available before processing the result.

## 5. Coordinate Conversion and Route Visualization

OSRM returns route coordinates in the following order:

`[longitude, latitude]`

Leaflet expects coordinates in the following order:

`[latitude, longitude]`

Therefore, the coordinates are converted before displaying the route on the map.

React Leaflet's `Polyline` component is used to draw the retrieved route.

The route is displayed using a blue line.

The map automatically adjusts its visible area using the route coordinates and Leaflet's `fitBounds()` functionality.

## 6. Distance and Duration Calculation

The OSRM response provides route distance in metres and estimated duration in seconds.

The application converts these values into more readable units.

**Distance conversion:**

`Distance (km) = Distance (metres) / 1000`

**Duration conversion:**

`Duration (minutes) = Duration (seconds) / 60`

The calculated values are displayed in a Route Information section below the map.

## 7. Validation and Error Handling

The application includes validation and error handling for route requests.

Implemented cases include:

- Preventing route calculation when the starting location and destination are identical.
- Displaying a loading message while retrieving a route.
- Handling unsuccessful HTTP responses.
- Handling cases where no route is returned.
- Displaying errors when route retrieval fails.

The application uses React state to manage route information, loading status, and error messages.

## 8. Testing and Results

The following route selections were tested:

| Starting Location | Destination |  Distance | Estimated Duration |
| ----------------- | ----------- | --------: | -----------------: |
| Colombo           | Kandy       | 114.40 km |        131 minutes |
| Kandy             | Colombo     | 113.16 km |        130 minutes |

Additional validation:

- Colombo → Colombo: Correctly displays a same-location validation message.
- Route markers: Starting and destination markers display correctly.
- Route visualization: Retrieved route is displayed as a blue polyline.
- Route information: Distance and estimated duration display correctly.
- ESLint: Passed without errors or warnings.
- Production build: Completed successfully.

_Note: Routing results are based on the OSRM service response at the time of testing. Results may change._

## 9. Limitations

The current implementation retrieves conventional driving routes using OSRM.

Although SafeRoute-SL is designed as an AI-powered flood-aware route intelligence project, the current routing implementation does not yet consider flood risk when selecting routes.

The existing flood prediction model uses monitoring-station data and does not directly verify road-level inundation.

Future development will require:

- Road-level flood-risk information.
- Geographic mapping between flood monitoring locations and road segments.
- Integration of flood-risk predictions into route evaluation.
- Risk-aware alternative route selection.

Therefore, the routes displayed in this version must not be interpreted as flood-safe routes.

## 10. Conclusion

Day 37 successfully introduced interactive route planning and visualization into SafeRoute-SL.

Users can select starting and destination locations, retrieve driving routes through OSRM, visualize routes on an interactive map, and view estimated distance and duration.

This implementation establishes the foundation for future flood-risk-aware route analysis and optimization.
