import { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup,
  Polyline,
  useMap,
} from "react-leaflet";
import L from "leaflet";

function createStationIcon(status) {
  const markerColor = status === "Active" ? "#22c55e" : "#ef4444";

  return L.divIcon({
    className: "custom-station-marker",
    html: `<div style="
      background-color: ${markerColor};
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

const routeLocations = {
  Colombo: [6.9271, 79.8612],
  Kandy: [7.2906, 80.6337],
};

const stations = [
  {
    id: 1,
    name: "Colombo Demo Station",
    position: [6.9271, 79.8612],
    type: "Demo Monitoring Station",
    status: "Active",
  },
  {
    id: 2,
    name: "Kandy Demo Location",
    position: [7.2906, 80.6337],
    type: "Demo Monitoring Station",
    status: "Inactive",
  },
];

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

function MapView({ startLocation, destinationLocation }) {
  const startPosition = routeLocations[startLocation];
  const destinationPosition = routeLocations[destinationLocation];
  const [routeCoordinates, setRouteCoordinates] = useState([]);
  const [routeInfo, setRouteInfo] = useState(null);
  const [routeError, setRouteError] = useState("");
  const [isLoadingRoute, setIsLoadingRoute] = useState(false);
  const isSameLocation = startLocation === destinationLocation;

  useEffect(() => {
    // Prevent route calculation when both locations are the same.

    async function fetchRoute() {
      setIsLoadingRoute(true);
      setRouteError("");
      setRouteInfo(null);
      setRouteCoordinates([]);
      try {
        // Request the driving route from the OSRM routing service.
        const url = `https://router.project-osrm.org/route/v1/driving/${startPosition[1]},${startPosition[0]};${destinationPosition[1]},${destinationPosition[0]}?overview=full&geometries=geojson`;
        const response = await fetch(url);

        if (!response.ok) {
          throw new Error("Unable to fetch route.");
        }

        const data = await response.json();
        if (!data.routes || data.routes.length === 0) {
          throw new Error("No route found between these locations.");
        }
        const coordinates = data.routes[0].geometry.coordinates;

        // Convert OSRM coordinates into Leaflet format.
        const leafletCoordinates = coordinates.map(([longitude, latitude]) => [
          latitude,
          longitude,
        ]);

        setRouteCoordinates(leafletCoordinates);
        const route = data.routes[0];

        setRouteInfo({
          distance: (route.distance / 1000).toFixed(2),
          duration: (route.duration / 60).toFixed(0),
        });
      } catch (error) {
        setRouteError(error.message);
      } finally {
        setIsLoadingRoute(false);
      }
    }

    fetchRoute();
  }, [startPosition, destinationPosition, startLocation, destinationLocation]);

  return (
    <div>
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

        {stations.map((station) => (
          <Marker
            key={station.id}
            position={station.position}
            icon={createStationIcon(station.status)}
          >
            <Popup>
              <div>
                <h3>{station.name}</h3>
                <p>Status: {station.status}</p>
                <p>Type: {station.type}</p>
                <p>Latitude: {station.position[0]}</p>
                <p>Longitude: {station.position[1]}</p>
              </div>
            </Popup>
          </Marker>
        ))}

        <Marker position={startPosition} icon={createRouteIcon("#16a34a")}>
          <Popup>Starting Location: {startLocation}</Popup>
        </Marker>

        <Marker
          position={destinationPosition}
          icon={createRouteIcon("#dc2626")}
        >
          <Popup>Destination: {destinationLocation}</Popup>
        </Marker>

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
      {isSameLocation && (
        <p className="prediction-error">
          Starting location and destination cannot be the same.
        </p>
      )}

      {!isSameLocation && isLoadingRoute && <p>Loading route...</p>}

      {!isSameLocation && routeError && (
        <p className="prediction-error">{routeError}</p>
      )}

      {!isSameLocation && routeInfo && (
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
