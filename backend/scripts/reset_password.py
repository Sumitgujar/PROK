"""Interactive password reset for one seeded local demo account."""
import asyncio
from getpass import getpass, GetPassWarning
import re
import sys
import warnings

from pymongo.errors import PyMongoError

from app.core.config import settings
from app.core.security import hash_password
from app.db.connection import close_db, connect_db, get_database


async def reset_password(db, email):
    selector = {"email": email.strip().lower(), "demo": True}
    if not await db.users.find_one(selector, {"_id": 1}):
        raise SystemExit("Demo account not found. Check .local/demo-accounts.")
    password = getpass("New password: ")
    if (len(password) < 8 or len(password.encode()) > 72
            or password != password.strip() or "\x00" in password):
        raise SystemExit("Use at least 8 characters, at most 72 bytes and no surrounding spaces.")
    if password != getpass("Confirm new password: "):
        raise SystemExit("Passwords do not match. Nothing changed.")
    result = await db.users.update_one(selector, {"$set": {"hashed_password": hash_password(password)}})
    if not result.matched_count:
        raise SystemExit("Account no longer available.")
    print("Password updated for this demo account only. Sign in with your new password.")


async def main():
    if (settings.database_name != "prok_dev"
            or not re.fullmatch(r"mongodb://127\.0\.0\.1:\d+", settings.mongodb_url)):
        raise SystemExit("Use scripts/prok reset-password with the local development database.")
    if not sys.stdin.isatty():
        raise SystemExit("Run this command in an interactive terminal.")
    warnings.simplefilter("error", GetPassWarning)
    try:
        await connect_db()
        await reset_password(get_database(), input("Demo email: "))
    except (KeyboardInterrupt, EOFError, GetPassWarning):
        raise SystemExit("Password reset cancelled.") from None
    except PyMongoError:
        raise SystemExit("Database error. Check the local MongoDB service.") from None
    finally:
        await close_db()


if __name__ == "__main__":
    asyncio.run(main())
