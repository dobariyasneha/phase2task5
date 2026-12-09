from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database import create_db_and_tables
from app.routers import students


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(
    title="FastAPI PostgreSQL Async CRUD API",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(students.router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
