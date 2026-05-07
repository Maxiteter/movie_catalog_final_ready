from app.schemas.movie import MovieCreate


def test_movie_create_schema():
    movie = MovieCreate(
        title="Интерстеллар",
        genre="Фантастика",
        year=2014,
        rating=8.7,
        description="Описание",
    )

    assert movie.title == "Интерстеллар"
    assert movie.rating == 8.7
