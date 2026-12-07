from fastapi.testclient import TestClient
from nicecar_api.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["service"] == "nicecar-api"


def test_public_consumer_provider_surface_status() -> None:
    for surface in ("public", "consumer", "provider"):
        response = client.get(f"/api/v1/{surface}/status")
        assert response.status_code == 200
        assert response.json()["surface"] == surface


def test_internal_surface_rejects_non_internal_requests() -> None:
    response_without_header = client.get("/api/v1/internal/status")
    assert response_without_header.status_code == 403

    response_provider_audience = client.get(
        "/api/v1/internal/status",
        headers={"X-NiceCar-Audience": "nicecar:provider"},
    )
    assert response_provider_audience.status_code == 403

    response_internal = client.get(
        "/api/v1/internal/status",
        headers={"X-NiceCar-Audience": "nicecar:internal"},
    )
    assert response_internal.status_code == 200
    assert response_internal.json()["surface"] == "internal"
