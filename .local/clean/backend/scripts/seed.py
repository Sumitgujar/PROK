"""Insert-only synthetic accounts for local development and isolated tests."""
import asyncio
import os
import re
from datetime import datetime, timezone

from app.db.connection import connect_db, get_database, close_db
from app.db.init_db import init_db
from app.core.config import settings
from app.core.security import hash_password
from app.models.user import UserRole



SEED_USERS = [
    {
        "name": "Arjun Sharma",
        "email": "student@prok.edu",
        "role": UserRole.student.value,
        "college_id": "STU2024001",
        "profile_collection": "students",
        "profile": {
            "student_id": "STU2024001",
            "department": "Computer Science",
            "year": 2,
            "semester": 1,
            "gpa": 3.5,
            "enrolled_course_ids": [],
        },
    },
    {
        "name": "Dr. Priya Nair",
        "email": "teacher@prok.edu",
        "role": UserRole.teacher.value,
        "college_id": "EMP2024001",
        "profile_collection": "teachers",
        "profile": {
            "employee_id": "EMP2024001",
            "department": "Computer Science",
            "designation": "Assistant Professor",
            "subjects": ["Data Structures", "Algorithms"],
            "course_ids": [],
        },
    },
    {
        "name": "PROK Admin",
        "email": "admin@prok.edu",
        "role": UserRole.admin.value,
        "college_id": "ADM2024001",
        "profile_collection": "admins",
        "profile": {
            "employee_id": "ADM2024001",
            "department": "Administration",
            "permissions": ["all"],
        },
    },
]



def development_password():
    password = os.environ.get("PROK_DEMO_PASSWORD", "")
    if (settings.database_name != "prok_dev"
            or not re.fullmatch(r"mongodb://127\.0\.0\.1:\d+", settings.mongodb_url)
            or len(password) < 16):
        raise RuntimeError("Use scripts/prok seed with the isolated development database")
    return password


async def seed_users(db, password):
    now = datetime.now(timezone.utc)
    for entry in SEED_USERS:
        identity = {"email": entry["email"], "college_id": entry["college_id"], "demo": True}
        user = await db.users.find_one(identity)
        if not user:
            await db.users.update_one(identity, {"$setOnInsert": {
                "name": entry["name"], "full_name": entry["name"],
                "hashed_password": hash_password(password), "role": entry["role"],
                "is_active": True, "created_at": now,
            }}, upsert=True)
            user = await db.users.find_one(identity)
        await db[entry["profile_collection"]].update_one(
            {"user_id": str(user["_id"])},
            {"$setOnInsert": {**entry["profile"], "college_id": entry["college_id"],
                              "created_at": now, "updated_at": now}}, upsert=True)


async def seed():
    password = development_password()
    try:
        await connect_db()
        await init_db()
        await seed_users(get_database(), password)
    finally:
        await close_db()


if __name__ == "__main__":
    asyncio.run(seed())
