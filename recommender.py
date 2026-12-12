"""Small, explainable content-based recommendation engine."""

from collections import Counter
import re


def tokenize(text: str) -> Counter:
    """Convert text into lowercase word counts."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return Counter(words)


def similarity(left: str, right: str) -> float:
    """Return cosine similarity between two text strings."""
    left_counts = tokenize(left)
    right_counts = tokenize(right)
    vocabulary = set(left_counts) | set(right_counts)
    if not vocabulary:
        return 0.0
    dot = sum(left_counts[word] * right_counts[word] for word in vocabulary)
    left_norm = sum(value * value for value in left_counts.values()) ** 0.5
    right_norm = sum(value * value for value in right_counts.values()) ** 0.5
    if not left_norm or not right_norm:
        return 0.0
    return dot / (left_norm * right_norm)


def recommend_movies(selected: dict, movies: list[dict], limit: int = 4) -> list[dict]:
    """Rank movies by content similarity, excluding the selected movie."""
    selected_text = f"{selected['title']} {selected['genres']} {selected['keywords']} {selected['overview']}"
    ranked = []
    for movie in movies:
        if movie["id"] == selected["id"]:
            continue
        text = f"{movie['title']} {movie['genres']} {movie['keywords']} {movie['overview']}"
        ranked.append((similarity(selected_text, text), movie))
    ranked.sort(key=lambda item: (item[0], float(item[1]["rating"])), reverse=True)
    return [movie for _, movie in ranked[:limit]]
