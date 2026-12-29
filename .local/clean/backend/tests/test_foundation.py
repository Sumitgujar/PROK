import pytest
from pymongo.errors import DuplicateKeyError

from app.db.connection import get_database
from app.db.init_db import COLLECTIONS, init_db
from scripts.seed import seed_users


async def test_ready_and_indexes(client, accounts):
    assert (await client.get("/ready")).json() == {"status": "ready"}
    assert (await client.get("/health")).status_code == 200
    db = get_database()
    await init_db()
    assert set(COLLECTIONS) <= set(await db.list_collection_names())
    for collection, name in [
        ("users", "email_1"), ("users", "college_id_1"),
        ("attendance_records", "session_id_1_student_id_1"),
        ("enrollments", "course_id_1_student_college_id_1"),
        ("scholarship_applications", "scholarship_id_1_student_id_1"),
    ]:
        assert (await db[collection].index_information())[name]["unique"]
    await seed_users(db, accounts["student"]["password"])
    assert await db.users.count_documents({}) == 3
    assert await db.students.count_documents({}) == 1
    with pytest.raises(DuplicateKeyError):
        await db.users.insert_one({"email": accounts["student"]["email"]})


@pytest.mark.parametrize("role,path", [
    ("student", "/attendance/student/summary"),
    ("teacher", "/attendance/teacher/courses"),
    ("admin", "/admin/stats"),
])
async def test_role_baseline(client, accounts, role, path):
    login = await client.post("/auth/login", json=accounts[role])
    assert login.status_code == 200
    headers = {"Authorization": "Bearer " + login.json()["access_token"]}
    me = (await client.get("/auth/me", headers=headers)).json()
    assert me["role"] == role and "hashed_password" not in me
    assert (await client.get(path, headers=headers)).status_code == 200
    if role != "admin":
        assert (await client.get("/admin/stats", headers=headers)).status_code == 403


async def test_upload_uses_disposable_directory(client, accounts, tmp_path):
    login = await client.post("/auth/login", json=accounts["student"])
    headers = {"Authorization": "Bearer " + login.json()["access_token"]}
    result = await client.post("/documents/upload", headers=headers,
                               data={"title": "Example", "doc_type": "identity"},
                               files={"file": ("sample.txt", b"synthetic", "text/plain")})
    assert result.status_code == 201
    assert result.json()["status"] == "UNDER_REVIEW"
    assert [p.read_bytes() for p in tmp_path.iterdir()] == [b"synthetic"]
    docs = (await client.get("/documents/my", headers=headers)).json()
    assert docs[0]["_id"] == result.json()["id"]


def test_openapi_contract(tmp_path, monkeypatch):
    import json
    from pathlib import Path
    from app.core.config import settings
    monkeypatch.setattr(settings, "upload_dir", str(tmp_path))
    from app.main import create_app
    spec = create_app().openapi()
    routes = {path: sorted(methods) for path, methods in spec["paths"].items()}
    baseline = Path(__file__).with_name("routes.json")
    assert routes == json.loads(baseline.read_text())
