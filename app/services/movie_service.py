from app.schemas.movie import MovieCreate, MovieResponse, MovieUpdate
from datetime import datetime

fake_movies_db = []

def create_movie(movie: MovieCreate):
	new_id = len(fake_movies_db) + 1
	created_at = datetime.now()

	movie_response = MovieResponse(
	id=new_id,
	title=movie.title,
	director=movie.director,
	year=movie.year,
	genre=movie.genre,
	rating=movie.rating,
	created_at=created_at
)

	fake_movies_db.append(movie_response)
	return movie_response

def get_movies():
	return fake_movies_db

def get_movie(movie_id):
	for movie in fake_movies_db:
		if movie.id == movie_id:
			return movie
	return None

def update_movie(movie_id: int, movie_update: MovieUpdate):
    for movie in fake_movies_db:
        if movie.id == movie_id:
            if movie_update.title is not None:
                movie.title = movie_update.title
            if movie_update.director is not None:
                movie.director = movie_update.director
            if movie_update.year is not None:
                movie.year = movie_update.year
            if movie_update.genre is not None:
                movie.genre = movie_update.genre
            if movie_update.rating is not None:
                movie.rating = movie_update.rating
            return movie
    return None

def delete_movie(movie_id: int):
	for movie in fake_movies_db:
		if movie.id == movie_id:
			fake_movies_db.remove(movie)
			return movie
	return None