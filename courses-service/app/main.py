from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.api.routes import courses
from app.database.base import Base
from app.database.connection import engine
from app.models import course


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Universidad XYZ - Courses Service",
    description="Microservicio REST para la gestión de cursos.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(courses.router)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "service": "courses-service"
    }


@app.get("/health/db", tags=["Health"])
def database_health_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "status": "ok",
        "database": "courses_db"
    }