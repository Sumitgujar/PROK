from app.db.connection import get_database

COLLECTIONS = [
    "users",
    "students",
    "teachers",
    "admins",
    "courses",
    "enrollments",
    "attendance_sessions",
    "attendance_records",
    "documents",
    "scholarships",
    "scholarship_applications",
    "recommendations",
    "interventions",
    "notifications",
    "ai_conversations",
]

async def init_db():
    db = get_database()

    # Create collections if they don't already exist
    existing = set(await db.list_collection_names())
    for col in COLLECTIONS:
        if col not in existing:
            await db.create_collection(col)

    # Create indexes
    await db.users.create_index("email", unique=True)
    await db.users.create_index("college_id", unique=True)

    await db.attendance_records.create_index(
        ["session_id", "student_id"],
        unique=True
    )

    # Additional indexes
    await db.courses.create_index("course_code")

    await db.enrollments.create_index(
        ["course_id", "student_college_id"],
        unique=True
    )

    await db.documents.create_index(
        ["student_id", "status"]
    )

    await db.scholarship_applications.create_index(
        ["scholarship_id", "student_id"],
        unique=True
    )

    await db.notifications.create_index(
        ["recipient_id", "is_read"]
    )

    await db.ai_conversations.create_index("user_id")

    await db.interventions.create_index(
        ["student_id", "status"]
    )

