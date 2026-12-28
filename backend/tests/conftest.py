"""Test configuration is independent of all developer database settings."""
import os
import secrets
import subprocess
from uuid import uuid4

import pytest
from httpx import ASGITransport, AsyncClient

# Fail closed even during test collection, before importing any app module.
os.environ.update(PROK_ENV_FILE="", MONGODB_URL="mongodb://127.0.0.1:1",
                  DATABASE_NAME="prok_test_" + uuid4().hex, SECRET_KEY=secrets.token_urlsafe(),
                  AI_PROVIDER_URL="", LOCAL_AI_URL="", AI_PROVIDER_API_KEY="", CORS_ORIGINS="[]")

IMAGE = "mongo:7.0@sha256:9854f7139445d766a9523571d6f047530c45547460ffcf8259eb2bf4264632ca"


def docker(*args):
    return subprocess.check_output(["docker", *args], text=True).strip()


@pytest.fixture(scope="session")
def test_uri():
    container = docker("run", "--rm", "-d", "--tmpfs", "/data/db", "--tmpfs",
                       "/data/configdb", "-p", "127.0.0.1::27017", IMAGE)
    try:
        address = docker("port", container, "27017/tcp")
        if not address.startswith("127.0.0.1:") or not address.split(":")[1].isdigit():
            raise RuntimeError("Unexpected test port binding")
        yield "mongodb://" + address
    finally:
        docker("stop", "-t", "3", container)


@pytest.fixture
def accounts():
    from scripts.seed import SEED_USERS
    password = secrets.token_urlsafe()
    return {item["role"]: {"email": item["email"], "password": password} for item in SEED_USERS}


@pytest.fixture
async def client(test_uri, accounts, tmp_path, monkeypatch):
    from app.core.config import settings
    from app.db.connection import get_database
    from scripts.seed import seed_users

    monkeypatch.setattr(settings, "mongodb_url", test_uri)
    monkeypatch.setattr(settings, "database_name", "prok_test_" + uuid4().hex)
    monkeypatch.setattr(settings, "upload_dir", str(tmp_path))
    from app.main import create_app
    app = create_app()
    async with app.router.lifespan_context(app):
        db = get_database()
        assert db.name.startswith("prok_test_")
        assert await db.users.count_documents({}) == 0
        await seed_users(db, accounts["student"]["password"])
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
            yield c
