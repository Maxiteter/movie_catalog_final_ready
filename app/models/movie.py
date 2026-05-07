from sqlalchemy import CheckConstraint, Column, Float, Integer, String

from app.db.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False, index=True)
    genre = Column(String(50), nullable=False, index=True)
    year = Column(Integer, nullable=False, index=True)
    rating = Column(Float, nullable=False, index=True)
    description = Column(String(500), nullable=True)

    __table_args__ = (
        CheckConstraint("year >= 1888", name="check_movie_year_min"),
        CheckConstraint("rating >= 0 AND rating <= 10", name="check_movie_rating_range"),
    )
