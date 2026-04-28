import sqlite3
from datetime import datetime

# DB 연결
conn = sqlite3.connect("movies.db", check_same_thread=False)
cursor = conn.cursor()

# 테이블 생성
cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie TEXT,
    liked BOOLEAN,
    timestamp TEXT
)
""")
conn.commit()


# 데이터 저장 함수
def save_feedback(movie, liked):
    cursor.execute(
        "INSERT INTO feedback (movie, liked, timestamp) VALUES (?, ?, ?)",
        (movie, liked, datetime.now().isoformat())
    )
    conn.commit()


# 데이터 조회 함수 (선택)
def get_all_feedback():
    cursor.execute("SELECT * FROM feedback")
    return cursor.fetchall()