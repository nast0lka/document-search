import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_index():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_search_returns_results():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/search?query=ВАЗ")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_search_empty_query():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/search?query=")
    assert response.status_code in [200, 422]


@pytest.mark.asyncio
async def test_delete_page():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/delete")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_delete_existing_document():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/delete", data={"id": 1})
    assert response.status_code == 200
    assert "Документ успешно удален" in response.text


@pytest.mark.asyncio
async def test_delete_nonexistent_document():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/delete", data={"id": 99999})
    assert response.status_code == 200
    assert "Документ не найден" in response.text