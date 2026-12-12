import csv
import sqlite3
from pathlib import Path

import streamlit as st

from recommender import recommend_movies


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "movies.csv"
DB_FILE = BASE_DIR / "reviews.db"


def load_movies() -> list[dict]:
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def init_database() -> None:
    with sqlite3.connect(DB_FILE) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                movie_id INTEGER NOT NULL,
                reviewer TEXT NOT NULL,
                rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
                review TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )


def movie_rating(movie_id: int, fallback: float) -> float:
    with sqlite3.connect(DB_FILE) as connection:
        result = connection.execute(
            "SELECT AVG(rating) FROM reviews WHERE movie_id = ?", (movie_id,)
        ).fetchone()[0]
    return round(float(result), 1) if result is not None else fallback


def save_review(movie_id: int, reviewer: str, rating: int, review: str) -> None:
    with sqlite3.connect(DB_FILE) as connection:
        connection.execute(
            "INSERT INTO reviews(movie_id, reviewer, rating, review) VALUES (?, ?, ?, ?)",
            (movie_id, reviewer.strip(), rating, review.strip()),
        )


st.set_page_config(page_title="CineScope", page_icon="🎬", layout="wide")
st.markdown(
    """
    <style>
    :root { --black: #05060b; --cyan: #6ee7ff; --violet: #c6a7ff; --ink: #f5f7ff; --muted: #aab4cb; --line: rgba(174, 188, 224, .20); }
    .stApp { background: radial-gradient(circle at 8% 0%, rgba(110,231,255,.13), transparent 28rem), radial-gradient(circle at 92% 100%, rgba(198,167,255,.13), transparent 30rem), var(--black); color: var(--ink); }
    [data-testid="stHeader"] { background: rgba(5, 6, 11, .35); }
    .block-container { max-width: 1180px; }
    .hero { position: relative; overflow: hidden; padding: 2.4rem; border: 1px solid var(--line); border-radius: 28px; background: linear-gradient(135deg, rgba(18, 24, 42, .84), rgba(8, 10, 18, .70)); box-shadow: 0 24px 80px rgba(0,0,0,.45), inset 0 1px rgba(255,255,255,.07); backdrop-filter: blur(24px); }
    .hero::after { content: ""; position: absolute; width: 14rem; height: 14rem; right: -5rem; top: -6rem; border-radius: 50%; border: 1px solid rgba(198,167,255,.35); box-shadow: 0 0 45px rgba(198,167,255,.20), inset 0 0 35px rgba(198,167,255,.12); }
    .eyebrow { color: var(--cyan); letter-spacing: .20em; text-transform: uppercase; font-size: .72rem; font-weight: 800; }
    .hero h1 { margin: .35rem 0; font-size: 3.4rem; letter-spacing: -.06em; background: linear-gradient(90deg, var(--ink), var(--cyan), var(--violet)); -webkit-background-clip: text; background-clip: text; color: transparent; }
    .hero p { color: var(--muted); font-size: 1.05rem; max-width: 700px; line-height: 1.65; }
    .card { position: relative; padding: 1.3rem; border: 1px solid var(--line); border-radius: 20px; background: linear-gradient(135deg, rgba(20,27,47,.78), rgba(9,12,22,.68)); margin-bottom: 1rem; box-shadow: 0 14px 36px rgba(0,0,0,.24), inset 0 1px rgba(255,255,255,.05); backdrop-filter: blur(18px); transition: transform .2s ease, border-color .2s ease, box-shadow .2s ease; }
    .card:hover { transform: translateY(-3px); border-color: rgba(110,231,255,.42); box-shadow: 0 18px 42px rgba(0,0,0,.34), 0 0 30px rgba(110,231,255,.08); }
    .tag { display: inline-block; padding: .28rem .62rem; margin: .18rem .18rem 0 0; border-radius: 999px; color: var(--cyan); background: rgba(110,231,255,.08); border: 1px solid rgba(110,231,255,.24); font-size: .76rem; }
    .stButton > button { border: 1px solid rgba(110,231,255,.35); background: linear-gradient(135deg, rgba(110,231,255,.16), rgba(198,167,255,.14)); color: var(--ink); box-shadow: 0 0 20px rgba(110,231,255,.06); }
    .stButton > button:hover { border-color: var(--cyan); color: var(--cyan); }
    .stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div { background: rgba(6,8,15,.72); border-color: var(--line); }
    .stSlider [data-baseweb="slider"] div { background-color: var(--cyan); }
    .muted { color: var(--muted); }
    </style>
    """,
    unsafe_allow_html=True,
)

init_database()
movies = load_movies()

st.markdown(
    '<div class="hero"><div class="eyebrow">Movie intelligence • review • discover</div><h1>CineScope</h1><p>A calm, cinematic space to review films and discover your next favourite through explainable recommendations.</p></div>',
    unsafe_allow_html=True,
)
st.write("")

with st.sidebar:
    st.markdown("### Explore the catalogue")
    search = st.text_input("Search", placeholder="Try: space, friendship, mystery")
    genres = sorted({genre.strip() for movie in movies for genre in movie["genres"].split(",")})
    selected_genre = st.selectbox("Genre", ["All genres"] + genres)
    sort_by = st.selectbox("Sort by", ["Rating", "Title", "Year"])

filtered = [movie for movie in movies if (
    not search.strip() or search.lower() in f"{movie['title']} {movie['genres']} {movie['keywords']} {movie['overview']}".lower()
) and (selected_genre == "All genres" or selected_genre in movie["genres"].split(", "))]
if sort_by == "Rating":
    filtered.sort(key=lambda movie: float(movie["rating"]), reverse=True)
elif sort_by == "Title":
    filtered.sort(key=lambda movie: movie["title"])
else:
    filtered.sort(key=lambda movie: int(movie["year"]), reverse=True)

st.markdown(f"#### {len(filtered)} films in your orbit")
if not filtered:
    st.info("No films match those filters. Try clearing the search or choosing All genres.")

for movie in filtered:
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        left, middle, right = st.columns([2, 4, 1])
        with left:
            st.markdown(f"### {movie['title']}")
            st.caption(f"{movie['year']}  ·  {movie['runtime']} min")
        with middle:
            st.markdown(movie["overview"])
            st.markdown("".join(f'<span class="tag">{tag}</span>' for tag in movie["genres"].split(", ")), unsafe_allow_html=True)
        with right:
            st.metric("Score", f"{movie_rating(int(movie['id']), float(movie['rating']))}/5")
            if st.button("Open", key=f"open-{movie['id']}"):
                st.session_state["selected_id"] = int(movie["id"])
        st.markdown('</div>', unsafe_allow_html=True)

selected_id = st.session_state.get("selected_id", int(filtered[0]["id"]) if filtered else None)
selected = next((movie for movie in movies if int(movie["id"]) == selected_id), None)
if selected:
    st.divider()
    st.markdown(f"## Review {selected['title']}")
    review_col, recommendation_col = st.columns(2)
    with review_col:
        with st.form("review-form", clear_on_submit=True):
            reviewer = st.text_input("Your name")
            rating = st.slider("Your rating", 1, 5, 4)
            review = st.text_area("Your review", placeholder="What worked for you?")
            submitted = st.form_submit_button("Save review")
            if submitted:
                if not reviewer.strip() or not review.strip():
                    st.error("Please enter your name and a review.")
                else:
                    save_review(int(selected["id"]), reviewer, rating, review)
                    st.success("Review saved locally.")
    with recommendation_col:
        st.markdown("### You may also like")
        for movie in recommend_movies(selected, movies):
            st.markdown(f"**{movie['title']}**  ·  {movie['genres']}  ·  {movie['rating']}/5")
            st.caption(movie["overview"])
