from pydantic import BaseModel, Field


class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    genre: str = Field(..., min_length=1, max_length=50)
    year: int = Field(..., ge=1888, le=2100)
    rating: float = Field(..., ge=0, le=10)
    description: str | None = Field(default=None, max_length=500)


class MovieCreate(MovieBase):
    pass


class MovieUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    genre: str | None = Field(default=None, min_length=1, max_length=50)
    year: int | None = Field(default=None, ge=1888, le=2100)
    rating: float | None = Field(default=None, ge=0, le=10)
    description: str | None = Field(default=None, max_length=500)


class MovieRead(MovieBase):
    id: int

    class Config:
        from_attributes = True
