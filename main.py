import ast
from datetime import datetime

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

from database import save_feedback


app = FastAPI()


# =========================
# 데이터 불러오기
# =========================
try:
    df = pd.read_csv("processed_movies.csv")
except FileNotFoundError:
    df = pd.DataFrame(columns=["title", "genre_ids", "rating", "popularity"])


# =========================
# 기분 → TMDB 장르 ID 매핑
# =========================
mood_map = {
    "우울": [35, 18],        # 코미디, 드라마
    "신남": [28, 12],        # 액션, 어드벤처
    "심심": [35, 10749],     # 코미디, 로맨스
    "힐링": [16, 10751, 18], # 애니메이션, 가족, 드라마
    "긴장감": [53, 9648],    # 스릴러, 미스터리
}


# =========================
# 요청 데이터 형식
# =========================
class PredictRequest(BaseModel):
    mood: str


class FeedbackRequest(BaseModel):
    movie: str
    liked: bool


# =========================
# 기본 확인용
# =========================
@app.get("/")
def root():
    return {"message": "server running"}


# =========================
# 장르 매칭 함수
# =========================
def parse_genre_ids(value):
    try:
        return ast.literal_eval(value) if isinstance(value, str) else value
    except Exception:
        return []


def has_matching_genre(movie_genres, target_genres):
    movie_genres = parse_genre_ids(movie_genres)
    return any(genre in movie_genres for genre in target_genres)


# =========================
# 영화 추천 API
# =========================
@app.post("/predict")
def predict(req: PredictRequest):
    mood = req.mood
    target_genres = mood_map.get(mood, [])

    if df.empty:
        return {
            "message": "영화 데이터 파일이 없습니다.",
            "recommendations": []
        }

    if not target_genres:
        return {
            "message": "지원하지 않는 기분입니다.",
            "available_moods": list(mood_map.keys()),
            "recommendations": []
        }

    result = df[df["genre_ids"].apply(lambda x: has_matching_genre(x, target_genres))]

    result = result.sort_values(
        by=["rating", "popularity"],
        ascending=False
    )

    recommendations = result.head(5)[
        ["title", "rating", "popularity"]
    ].to_dict(orient="records")

    return {
        "mood": mood,
        "recommendations": recommendations
    }


# =========================
# 피드백 API
# =========================
@app.post("/feedback")
def feedback(req: FeedbackRequest):
    save_feedback(req.movie, req.liked)

    return {
        "message": "feedback saved in DB"
    }