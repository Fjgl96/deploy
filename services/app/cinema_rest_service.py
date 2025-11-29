from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

@app.get("/movies", response_model=List[Dict])
def get_movies():
    """
    API REST que retorna la cartelera de películas.
    """
    return [
        {"id": 1, "title": "Dune 3", "showtimes": ["18:00", "21:00"]},
        {"id": 2, "title": "Inside Out 2", "showtimes": ["16:00", "20:00"]},
        {"id": 3, "title": "Gladiator 2", "showtimes": ["17:30", "22:00"]}
    ]
