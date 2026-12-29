import secrets

import pytest

from app.db.connection import get_database
from scripts import reset_password


async def test_reset_only_selected_demo_account(client, accounts, monkeypatch):
    admin = accounts["admin"]
    new = secrets.token_urlsafe()
    monkeypatch.setattr(reset_password, "getpass", lambda _: new)
    await reset_password.reset_password(get_database(), admin["email"].upper())
    assert (await client.post("/auth/login", json=admin)).status_code == 401
    assert (await client.post("/auth/login", json=admin | {"password": new})).status_code == 200
    assert (await client.post("/auth/login", json=accounts["student"])).status_code == 200


async def test_reset_rejects_mismatch_and_non_demo(client, accounts, monkeypatch):
    admin = accounts["admin"]
    answers = iter([secrets.token_urlsafe(), secrets.token_urlsafe()])
    monkeypatch.setattr(reset_password, "getpass", lambda _: next(answers))
    db = get_database()
    with pytest.raises(SystemExit, match="do not match"):
        await reset_password.reset_password(db, admin["email"])
    await db.users.update_one({"email": admin["email"]}, {"$set": {"demo": False}})
    with pytest.raises(SystemExit, match="not found"):
        await reset_password.reset_password(db, admin["email"])
    assert (await client.post("/auth/login", json=admin)).status_code == 200
