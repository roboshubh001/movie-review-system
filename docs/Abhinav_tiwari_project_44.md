# CineScope: Movie Review & Recommendation System

**Student name:** Replace with your name  
**Roll number:** Replace with your roll number  
**Course:** Replace with course name  

## 1. Abstract

CineScope is a web-based movie review and recommendation system. Users can browse a movie catalogue, search and filter films, submit a rating and written review, and receive recommendations for similar films. The project uses a simple, explainable content-based approach so that a beginner can understand and demonstrate the logic.

## 2. Problem statement

Movie catalogues can contain many choices, making it difficult for a viewer to find a relevant film. The system solves this by combining movie metadata with user reviews and suggesting films with related themes, genres, and keywords.

## 3. Objectives

1. Create a clean movie catalogue interface.
2. Allow users to search, filter, and sort movies.
3. Store reviews and ratings in a local database.
4. Recommend related movies using text similarity.
5. Package complete source code and documentation for evaluation.

## 4. Technology used

- Python
- Streamlit for the user interface
- SQLite for local review storage
- CSV for the starter movie dataset
- Python standard library for the recommendation algorithm

## 5. System design

The user selects a movie. The application combines its title, genres, keywords, and overview into one text profile. It compares that profile with every other movie using cosine similarity over word counts. The highest-scoring movies are displayed as recommendations. Reviews are inserted into SQLite and used to show a live score for each film.

## 6. Modules

- `app.py`: interface, filters, forms, database setup, and review storage.
- `recommender.py`: tokenization, similarity calculation, and ranking.
- `data/movies.csv`: starter catalogue.
- `tests/test_recommender.py`: tests for the recommendation logic.

## 7. How to run

```text
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## 8. Testing

The included tests verify case-insensitive tokenization, identical-text similarity, and exclusion of the selected movie from recommendations.

## 9. Limitations

The starter dataset is small, reviews are stored only on the local machine, and the system does not yet have login or collaborative filtering. These are intentional scope limits for a reliable college submission.

## 10. Future scope

The system can later add authenticated users, a larger legally sourced dataset, poster images, sentiment analysis, collaborative filtering, an admin panel, cloud deployment, and an API.

## 11. Conclusion

CineScope demonstrates a complete, testable software project: a user interface, persistent data, an explainable recommendation method, automated checks, and professional documentation.
