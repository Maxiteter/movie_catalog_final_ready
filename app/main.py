from fastapi import FastAPI

from app.api.movies import router as movies_router
from app.db.database import Base, engine


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Movie Catalog API",
    description="CRUD API для каталога фильмов с базой данных SQLite и валидацией.",
    version="1.0.0",
)

app.include_router(movies_router)


@app.get("/")
def root():
    return {
        "message": "Movie Catalog API работает",
        "docs": "/docs",
    }
