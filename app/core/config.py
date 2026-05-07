from pydantic import BaseModel


class Settings(BaseModel):
    app_title: str = "Movie Catalog API"
    database_url: str = "sqlite:///./movies.db"


settings = Settings()
