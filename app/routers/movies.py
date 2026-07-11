from fastapi import APIRouter, HTTPException
from app.schemas.movie import MovieCreate, MovieResponse, MovieUpdate
from app.services import movie_service

router = APIRouter(tags=["Movies"])


@router.post("/movies", response_model=MovieResponse, status_code=201)
def create_movie(movie: MovieCreate) -> MovieResponse:
    return movie_service.create_movie(movie)


@router.get("/movies", response_model=list[MovieResponse])
def get_movies() -> list[MovieResponse]:
    return movie_service.get_movies()


@router.get("/movies/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int) -> MovieResponse:
    movie = movie_service.get_movie(movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@router.put("/movies/{movie_id}", response_model=MovieResponse)
def update_movie(movie_id: int, movie_update: MovieUpdate) -> MovieResponse:
    movie = movie_service.update_movie(movie_id, movie_update)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@router.delete("/movies/{movie_id}", response_model=MovieResponse)
def delete_movie(movie_id: int) -> MovieResponse:
    movie = movie_service.delete_movie(movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie