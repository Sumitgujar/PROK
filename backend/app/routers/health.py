from fastapi import APIRouter, HTTPException
from pymongo.errors import PyMongoError

from app.db.connection import get_database

router = APIRouter()


@router.get("/")
@router.get("/health")
async def health():
    return {"status": "ok", "service": "PROK Backend"}


@router.get("/ready")
async def ready():
    try:
        await get_database().command("ping")
    except PyMongoError as exc:
        raise HTTPException(503, "Database unavailable") from exc
    return {"status": "ready"}
