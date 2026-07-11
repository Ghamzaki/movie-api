from pydantic import BaseModel
from datetime import datetime

class MovieBase(BaseModel):
    title: str
    director: str
    year: int
    genre: str
    rating: float | None = None

class MovieCreate(MovieBase):
    pass

class MovieUpdate(BaseModel):
    title: str | None = None
    director: str | None = None
    year: int | None = None
    genre: str | None = None
    rating: float | None = None

class MovieResponse(MovieBase):
    id: int
    created_at: datetime