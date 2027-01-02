import { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup,
  Polyline,
  useMap,
  useMapEvents,
} from "react-leaflet";
import L from "leaflet";

// Create a neutral blue marker for monitoring stations.
function createStationIcon() {
  return L.divIcon({
    className: "custom-station-marker",
    html: `<div style="
      background-color: #2563eb;
      width: 18px;
      height: 18px;
      border: 3px solid white;
      border-radius: 50%;
      box-shadow: 0 1px 5px rgba(0,0,0,0.4);
    "></div>`,
    iconSize: [18, 18],
    iconAnchor: [9, 9],
  });
}

// Create separate markers for route locations.
function createRouteIcon(color) {
  return L.divIcon({
    className: "custom-route-marker",
    html: `<div style="
      background-color: ${color};
      width: 22px;
      height: 22px;
      border: 4px solid white;
      border-radius: 50%;
      box-shadow: 0 1px 6px rgba(0,0,0,0.5);
    "></div>`,
    iconSize: [30, 30],
    iconAnchor: [15, 15],
  });
}

// Coordinates of available route planning cities.
const routeLocations = {
  Colombo: [6.9271, 79.8612],
  Kandy: [7.2906, 80.6337],
  Galle: [6.0535, 80.221],
  Matara: [5.9549, 80.555],
  Jaffna: [9.6615, 80.0255],
  Trincomalee: [8.5874, 81.2152],
  Batticaloa: [7.7102, 81.6924],
  Anuradhapura: [8.3114, 80.4037],
  Kurunegala: [7.4863, 80.3623],
  Badulla: [6.9934, 81.055],
  Ratnapura: [6.7056, 80.3847],
  "Nuwara Eliya": [6.9497, 80.7891],
};

// Automatically adjust the map to display the calculated route.
function FitRoute({ routeCoordinates }) {
  const map = useMap();

  useEffect(() => {
    if (routeCoordinates.length > 0) {
      map.fitBounds(routeCoordinates, {
        padding: [50, 50],
      });
    }
  }, [map, routeCoordinates]);

  return null;
}

// Move the map to the user's current GPS location.
function MoveToCurrentLocation({ currentLocation }) {
  const map = useMap();

  useEffect(() => {
    if (currentLocation) {
      map.setView([currentLocation.latitude, currentLocation.longitude], 13);
    }
  }, [map, currentLocation]);

  return null;
}

// Capture a destination when the user clicks the map.
function MapClickHandler({ selectingDestination, onDestinationSelect }) {
  useMapEvents({
    click(event) {
      if (selectingDestination) {
        onDestinationSelect({
          latitude: event.latlng.lat,
          longitude: event.latlng.lng,
        });
      }
    },
  });

  return null;
}

// Display stations and calculate routes using cities or selected coordinates.
function MapView({ startLocation, destinationLocation, stations = [] }) {
  const [currentLocation, setCurrentLocation] = useState(null);
  const [gpsLoading, setGpsLoading] = useState(false);
  const [gpsError, setGpsError] = useState("");

  const [useGPS, setUseGPS] = useState(false);

  const [selectedDestination, setSelectedDestination] = useState(null);
  const [selectingDestination, setSelectingDestination] = useState(false);

  const [routeCoordinates, setRouteCoordinates] = useState([]);
  const [routeInfo, setRouteInfo] = useState(null);
  const [routeError, setRouteError] = useState("");
  const [isLoadingRoute, setIsLoadingRoute] = useState(false);

  // Get the coordinates of the selected city.
  const cityStartPosition = routeLocations[startLocation];
  const cityDestinationPosition = routeLocations[destinationLocation];

  // Use GPS coordinates when the user enables current location.
  const startPosition =
    useGPS && currentLocation
      ? [currentLocation.latitude, currentLocation.longitude]
      : cityStartPosition;

  // Use the manually selected map destination when available.
  const destinationPosition = selectedDestination
    ? [selectedDestination.latitude, selectedDestination.longitude]
    : cityDestinationPosition;

  // Check whether the selected start and destination are identical.
  const isSameLocation =
    startPosition &&
    destinationPosition &&
    startPosition[0] === destinationPosition[0] &&
    startPosition[1] === destinationPosition[1];

  // Request the user's current location through the browser.
  const handleGetCurrentLocation = () => {
    if (!navigator.geolocation) {
      setGpsError("Geolocation is not supported by this browser.");
      return;
    }

    setGpsLoading(true);
    setGpsError("");

    navigator.geolocation.getCurrentPosition(
      (position) => {
        const coordinates = {
          latitude: position.coords.latitude,
          longitude: position.coords.longitude,
        };

        setCurrentLocation(coordinates);
        setUseGPS(true);
        setGpsLoading(false);
      },
      (error) => {
        setGpsLoading(false);

        if (error.code === error.PERMISSION_DENIED) {
          setGpsError(
            "Location permission was denied. Please allow location access.",
          );
        } else if (error.code === error.POSITION_UNAVAILABLE) {
          setGpsError("Your current location is unavailable.");
        } else if (error.code === error.TIMEOUT) {
          setGpsError("Location request timed out. Please try again.");
        } else {
          setGpsError("Unable to retrieve your current location.");
        }
      },
      {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 0,
      },
    );
  };

  // Save the destination coordinates selected on the map.
  const handleDestinationSelect = (coordinates) => {
    setSelectedDestination(coordinates);
    setSelectingDestination(false);
    setRouteError("");
  };

  // Reset GPS and map-selected destination to the city dropdown values.
  const handleResetRoute = () => {
    setUseGPS(false);
    setSelectedDestination(null);
    setSelectingDestination(false);
    setGpsError("");
    setRouteError("");
  };

  // Fetch a driving route from the OSRM routing service.
  useEffect(() => {
    if (!startPosition || !destinationPosition) {
      return;
    }

    if (isSameLocation) {
      setRouteCoordinates([]);
      setRouteInfo(null);
      setRouteError("Starting location and destination cannot be the same.");
      setIsLoadingRoute(false);
      return;
    }

    const controller = new AbortController();

    async function fetchRoute() {
      setIsLoadingRoute(true);
      setRouteError("");
      setRouteInfo(null);
      setRouteCoordinates([]);

      try {
        // OSRM requires coordinates in longitude,latitude order.
        const url = `https://router.project-osrm.org/route/v1/driving/${startPosition[1]},${startPosition[0]};${destinationPosition[1]},${destinationPosition[0]}?overview=full&geometries=geojson`;

        const response = await fetch(url, {
          signal: controller.signal,
        });

        if (!response.ok) {
          throw new Error("Unable to fetch route.");
        }

        const data = await response.json();

        if (!data.routes || data.routes.length === 0) {
          throw new Error("No route found between these locations.");
        }

        const route = data.routes[0];

        // Convert OSRM coordinates into Leaflet latitude,longitude format.
        const leafletCoordinates = route.geometry.coordinates.map(
          ([longitude, latitude]) => [latitude, longitude],
        );

        setRouteCoordinates(leafletCoordinates);

        // Store route distance and estimated travel duration.
        setRouteInfo({
          distance: (route.distance / 1000).toFixed(2),
          duration: (route.duration / 60).toFixed(0),
        });
      } catch (error) {
        if (error.name !== "AbortError") {
          setRouteError(error.message);
        }
      } finally {
        if (!controller.signal.aborted) {
          setIsLoadingRoute(false);
        }
      }
    }

    fetchRoute();

    // Cancel outdated route requests when the selected locations change.
    return () => {
      controller.abort();
    };
  }, [
    startPosition?.[0],
    startPosition?.[1],
    destinationPosition?.[0],
    destinationPosition?.[1],
    isSameLocation,
  ]);

  return (
    <div>
      {/* Controls for GPS and map-based destination selection. */}
      <div className="map-controls">
        <button
          type="button"
          onClick={handleGetCurrentLocation}
          disabled={gpsLoading}
        >
          {gpsLoading ? "Getting Location..." : "Use My Current Location"}
        </button>

        <button
          type="button"
          onClick={() => {
            setSelectingDestination(true);
            setRouteError("");
          }}
        >
          Choose Destination on Map
        </button>

        <button type="button" onClick={handleResetRoute}>
          Reset Route
        </button>
      </div>

      {/* Display GPS and destination selection messages. */}
      {gpsError && <p className="prediction-error">{gpsError}</p>}

      {selectingDestination && (
        <p>Click anywhere on the map to select your destination.</p>
      )}

      {currentLocation && useGPS && (
        <p>
          Current location selected: {currentLocation.latitude.toFixed(5)},{" "}
          {currentLocation.longitude.toFixed(5)}
        </p>
      )}

      {selectedDestination && (
        <p>
          Map destination: {selectedDestination.latitude.toFixed(5)},{" "}
          {selectedDestination.longitude.toFixed(5)}
        </p>
      )}

      {/* Display the monitoring stations and selected route. */}
      <MapContainer
        center={[7.8731, 80.7718]}
        zoom={7}
        style={{ height: "500px", width: "100%" }}
      >
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        <FitRoute routeCoordinates={routeCoordinates} />

        <MoveToCurrentLocation
          currentLocation={useGPS ? currentLocation : null}
        />

        <MapClickHandler
          selectingDestination={selectingDestination}
          onDestinationSelect={handleDestinationSelect}
        />

        {/* Display all monitoring stations from the backend API. */}
        {stations.map((station) => (
          <Marker
            key={station.node_id}
            position={[station.latitude, station.longitude]}
            icon={createStationIcon()}
          >
            <Popup>
              <div>
                <h3>{station.station_name}</h3>
                <p>
                  <strong>Station ID:</strong> {station.node_id}
                </p>
                <p>
                  <strong>Basin:</strong> {station.basin}
                </p>
                <p>
                  <strong>Elevation:</strong>{" "}
                  {station.elevation_m ?? "Not available"} m
                </p>
                <p>
                  <strong>Latitude:</strong> {station.latitude}
                </p>
                <p>
                  <strong>Longitude:</strong> {station.longitude}
                </p>
              </div>
            </Popup>
          </Marker>
        ))}

        {/* Display the user's current GPS location. */}
        {currentLocation && (
          <Marker
            position={[currentLocation.latitude, currentLocation.longitude]}
            icon={createRouteIcon("#16a34a")}
          >
            <Popup>Your Current Location</Popup>
          </Marker>
        )}

        {/* Display the selected starting location. */}
        {startPosition && !useGPS && (
          <Marker position={startPosition} icon={createRouteIcon("#16a34a")}>
            <Popup>Starting Location: {startLocation}</Popup>
          </Marker>
        )}

        {/* Display the destination selected on the map or dropdown. */}
        {destinationPosition && (
          <Marker
            position={destinationPosition}
            icon={createRouteIcon("#dc2626")}
          >
            <Popup>
              {selectedDestination
                ? "Selected Map Destination"
                : `Destination: ${destinationLocation}`}
            </Popup>
          </Marker>
        )}

        {/* Display the calculated driving route. */}
        {routeCoordinates.length > 0 && (
          <Polyline
            positions={routeCoordinates}
            pathOptions={{
              color: "#2563eb",
              weight: 5,
              opacity: 0.8,
            }}
          />
        )}
      </MapContainer>

      {/* Display route calculation status and errors. */}
      {isSameLocation && (
        <p className="prediction-error">
          Starting location and destination cannot be the same.
        </p>
      )}

      {isLoadingRoute && <p>Loading route...</p>}

      {routeError && <p className="prediction-error">{routeError}</p>}

      {/* Display route distance and estimated travel duration. */}
      {routeInfo && (
        <div className="route-info">
          <h3>Route Information</h3>
          <p>Distance: {routeInfo.distance} km</p>
          <p>Estimated Duration: {routeInfo.duration} minutes</p>
        </div>
      )}
    </div>
  );
}

export default MapView;
