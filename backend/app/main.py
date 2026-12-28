from app.core.config import settings
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.db.connection import connect_db, close_db
from app.db.init_db import init_db
from app.routers import (
    health,
    auth,
    attendance,
    documents,
    scholarships,
    courses,
    notifications,
    dashboard,
    admin,
    intelligence,
    interventions,
    ai,
)
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await connect_db()
        await init_db()
        yield
    finally:
        await close_db()


def create_app():
    app = FastAPI(title="PROK API", version="5.0.0", lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    os.makedirs(settings.upload_dir, exist_ok=True)
    app.mount("/files", StaticFiles(directory=settings.upload_dir), name="files")

    for router in [
        health.router,
        auth.router,
        attendance.router,
        documents.router,
        scholarships.router,
        courses.router,
        notifications.router,
        dashboard.router,
        admin.router,
        intelligence.router,
        interventions.router,
        ai.router,
    ]:
        app.include_router(router)
    return app


app = create_app()
