import pytest

@pytest.mark.asyncio
async def test_health(client):
    r = await client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

@pytest.mark.asyncio
async def test_login(client, accounts):
    r = await client.post("/auth/login", json=accounts["student"])
    assert r.status_code == 200
    assert "access_token" in r.json()

@pytest.mark.asyncio
async def test_login_invalid(client, accounts):
    r = await client.post("/auth/login", json=accounts["student"] | {"password": "invalid"})
    assert r.status_code == 401

@pytest.mark.asyncio
async def test_me(client, accounts):
    login = await client.post("/auth/login", json=accounts["student"])
    token = login.json()["access_token"]
    r = await client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json()["role"] == "student"
