# 🎬 AI Practice Movie Recommendation API

FastAPI를 기반으로 구현한 **영화 추천 API 프로젝트**입니다.
사용자의 기분에 따라 영화를 추천하고, 사용자 피드백을 저장하는 간단한 추천 시스템입니다.

---

## 📌 프로젝트 개요

OTT 플랫폼에서 어떤 영화를 볼지 고민하는 문제를 해결하기 위해
사용자의 **현재 기분**을 기반으로 영화를 추천하는 API를 구현했습니다.

---

## ⚙️ 주요 기능

### 1. 영화 추천 API (`/predict`)

* 사용자의 기분 입력
* 기분에 맞는 장르 기반 영화 추천
* 평점 및 인기도 기준으로 상위 5개 반환

---

### 2. 사용자 피드백 API (`/feedback`)

* 추천된 영화에 대한 좋아요/싫어요 저장
* SQLite DB에 사용자 반응 기록

---

## 🧠 추천 방식

* **콘텐츠 기반 추천 (Content-Based)**

  * 영화 장르 기반 필터링

* **규칙 기반 추천 (Rule-Based)**

  * 기분 → 장르 매핑

    * 우울 → 코미디, 드라마
    * 신남 → 액션, 어드벤처

---

## 🗂️ 프로젝트 구조

```plaintext
AI-PRACTICE-API/
 ├─ main.py                # FastAPI 서버
 ├─ database.py            # DB 처리 로직
 ├─ processed_movies.csv   # 영화 데이터
 ├─ requirements.txt       # 패키지 목록
 ├─ .gitignore
```

---

## 🛠️ 사용 기술

* Python
* FastAPI
* Pandas
* SQLite

---

## 🚀 실행 방법

```bash
# 가상환경 생성
python -m venv venv

# 가상환경 실행 (Windows)
venv\Scripts\activate

# 패키지 설치
pip install -r requirements.txt

# 서버 실행
uvicorn main:app --reload
```

---

## 📡 API 테스트

서버 실행 후 아래 주소에서 테스트 가능:

```text
http://127.0.0.1:8000/docs
```

---

## 📊 예시 요청

### /predict

```json
{
  "mood": "우울"
}
```

---

## 💡 향후 개선 방향

* 사용자 개인화 추천 (User 기반 추천)
* 감정 분석 기반 자동 입력
* 웹 UI 추가
* Docker 기반 배포

---

## 📝 한 줄 요약

> FastAPI를 활용하여 기분 기반 영화 추천과 사용자 피드백 저장 기능을 구현한 API 프로젝트
