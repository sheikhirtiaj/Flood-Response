# Day 1 architecture

## High-level design

```mermaid
flowchart TD
    Resident[Resident / Volunteer] --> Mobile[Expo React Native app]
    Mobile --> API[FastAPI REST API]
    API --> DB[(PostgreSQL + PostGIS)]
    Official[BWDB / FFWC / BMD] -. future data adapters .-> API
    OSM[OpenStreetMap] -. future map tiles / geocoding .-> Mobile
```

## Current implementation boundary

- The mobile application renders a development dashboard for the Islampur pilot.
- The dashboard explicitly states that live data is not connected.
- FastAPI exposes a health endpoint and system metadata endpoint.
- Docker Compose defines a local PostGIS database and API service.
- The API does **not** connect to or query PostgreSQL yet.
- No authentication, personal data collection, community report submission, push notification, or routing feature is implemented yet.

## Planned data flow

1. Fetch official observations and forecasts from an approved source or published feed.
2. Validate units, station/upazila mapping, issue time, observation time, and freshness.
3. Store source records with provenance and retrieval metadata.
4. Expose normalized, read-only API responses to the mobile app.
5. Accept community reports separately and mark them `pending_verification` until reviewed.
6. Show verified status and timestamps in the app; never mix unverified reports with official observations.

## Initial API contract

### `GET /api/v1/health`

```json
{
  "status": "ok",
  "service": "flood-response-api",
  "version": "0.1.0"
}
```

### `GET /api/v1/system/info`

Returns the API name, version, and current application environment. It does not expose secrets or database credentials.
