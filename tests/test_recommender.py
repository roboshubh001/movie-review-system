import unittest

from recommender import recommend_movies, similarity, tokenize


MOVIES = [
    {"id": "1", "title": "Space One", "genres": "Sci-Fi, Drama", "keywords": "space, science", "overview": "A family explores space.", "rating": "4.5"},
    {"id": "2", "title": "Space Two", "genres": "Sci-Fi, Adventure", "keywords": "space, survival", "overview": "A scientist survives on Mars.", "rating": "4.2"},
    {"id": "3", "title": "Courtroom", "genres": "Drama", "keywords": "law, justice", "overview": "A lawyer seeks justice.", "rating": "4.8"},
]


class RecommenderTests(unittest.TestCase):
    def test_tokenize_is_case_insensitive(self):
        self.assertEqual(tokenize("Space space!"), {"space": 2})

    def test_same_text_has_maximum_similarity(self):
        self.assertAlmostEqual(similarity("space science", "space science"), 1.0)

    def test_selected_movie_is_not_recommended(self):
        results = recommend_movies(MOVIES[0], MOVIES, limit=2)
        self.assertNotIn("1", [movie["id"] for movie in results])
        self.assertEqual(results[0]["id"], "2")


if __name__ == "__main__":
    unittest.main()
