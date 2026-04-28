import requests
import pandas as pd
import os
from dotenv import load_dotenv

# .env 불러오기
load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

BASE_URL = "https://api.themoviedb.org/3"

movies = []

for page in range(1, 6):
    url = f"{BASE_URL}/movie/popular?api_key={API_KEY}&language=en-US&page={page}"
    response = requests.get(url).json()

    for m in response["results"]:
        movies.append({
            "title": m["title"],
            "genre_ids": m["genre_ids"],
            "rating": m["vote_average"],
            "popularity": m["popularity"]
        })

df = pd.DataFrame(movies)

df.to_csv("processed_movies.csv", index=False)

print("CSV 생성 완료")