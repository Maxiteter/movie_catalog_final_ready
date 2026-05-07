from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

from app.models.movie import Movie
from app.schemas.movie import MovieCreate, MovieUpdate


def get_movies(
    db: Session,
    genre: str | None = None,
    year: int | None = None,
    search: str | None = None,
    sort_by: str = "id",
    sort_order: str = "asc",
) -> list[Movie]:
    query = db.query(Movie)

    if genre:
        query = query.filter(Movie.genre.ilike(f"%{genre}%"))

    if year:
        query = query.filter(Movie.year == year)

    if search:
        query = query.filter(Movie.title.ilike(f"%{search}%"))

    allowed_sort_fields = {
        "id": Movie.id,
        "title": Movie.title,
        "genre": Movie.genre,
        "year": Movie.year,
        "rating": Movie.rating,
    }

    sort_column = allowed_sort_fields.get(sort_by, Movie.id)

    if sort_order == "desc":
        query = query.order_by(desc(sort_column))
    else:
        query = query.order_by(asc(sort_column))

    return query.all()


def get_movie_by_id(db: Session, movie_id: int) -> Movie | None:
    return db.query(Movie).filter(Movie.id == movie_id).first()


def create_movie(db: Session, movie_data: MovieCreate) -> Movie:
    movie = Movie(**movie_data.model_dump())
    db.add(movie)
    db.commit()
    db.refresh(movie)
    return movie


def update_movie(db: Session, movie: Movie, movie_data: MovieUpdate) -> Movie:
    update_data = movie_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(movie, field, value)

    db.commit()
    db.refresh(movie)
    return movie


def delete_movie(db: Session, movie: Movie) -> None:
    db.delete(movie)
    db.commit()
