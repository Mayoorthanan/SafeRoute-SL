import { useEffect } from "react";
import { MapContainer, TileLayer, Marker, Popup, useMap } from "react-leaflet";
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

function FitMarkers() {
  const map = useMap();

  useEffect(() => {
    const bounds = stations.map((station) => station.position);

    map.fitBounds(bounds, { padding: [50, 50] });
  }, [map]);

  return null;
}

function MapView() {
  return (
    <MapContainer
      center={[7.8731, 80.7718]}
      zoom={7}
      style={{ height: "500px", width: "100%" }}
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />

      <FitMarkers />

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
    </MapContainer>
  );
}

export default MapView;
