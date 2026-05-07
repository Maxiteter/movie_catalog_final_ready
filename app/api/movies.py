from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.movie import MovieCreate, MovieRead, MovieUpdate
from app.services.movie_service import (
    create_movie,
    delete_movie,
    get_movie_by_id,
    get_movies,
    update_movie,
)


router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("/", response_model=list[MovieRead])
def read_movies(
    genre: str | None = Query(default=None, description="Фильтр по жанру"),
    year: int | None = Query(default=None, ge=1888, le=2100, description="Фильтр по году"),
    search: str | None = Query(default=None, description="Поиск по названию"),
    sort_by: str = Query(default="id", pattern="^(id|title|genre|year|rating)$"),
    sort_order: str = Query(default="asc", pattern="^(asc|desc)$"),
    db: Session = Depends(get_db),
):
    return get_movies(
        db=db,
        genre=genre,
        year=year,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.get("/{movie_id}", response_model=MovieRead)
def read_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = get_movie_by_id(db, movie_id)

    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден",
        )

    return movie


@router.post("/", response_model=MovieRead, status_code=status.HTTP_201_CREATED)
def create_new_movie(movie_data: MovieCreate, db: Session = Depends(get_db)):
    return create_movie(db, movie_data)


@router.patch("/{movie_id}", response_model=MovieRead)
def update_existing_movie(
    movie_id: int,
    movie_data: MovieUpdate,
    db: Session = Depends(get_db),
):
    movie = get_movie_by_id(db, movie_id)

    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден",
        )

    return update_movie(db, movie, movie_data)


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = get_movie_by_id(db, movie_id)

    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден",
        )

    delete_movie(db, movie)
    return None
