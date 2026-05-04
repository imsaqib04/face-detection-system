import pytest


@pytest.mark.asyncio
async def test_get_roi_empty_returns_list(client):
    response = await client.get("/api/v1/roi")
    assert response.status_code == 200
    data = response.json()
    assert "records" in data
    assert isinstance(data["records"], list)
    assert data["total"] >= 0


@pytest.mark.asyncio
async def test_get_roi_pagination(client):
    response = await client.get("/api/v1/roi?limit=10&offset=0")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_roi_invalid_limit(client):
    response = await client.get("/api/v1/roi?limit=0")
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_health_endpoint(client):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
