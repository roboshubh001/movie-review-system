# CineScope — Movie Review & Recommendation System

CineScope is a beginner-friendly college project built with Python and Streamlit. It lets a user browse movies, submit a review, and receive content-based recommendations using genres, keywords, and descriptions.

## Features

- Search and filter a small movie catalogue
- View movie details and average rating
- Save reviews locally in SQLite
- Recommend similar movies with a transparent keyword-similarity algorithm
- Premium dark glassmorphism interface with restrained holographic accents
- No API key or internet connection required for the demo

## Project structure

```text
movie-review-system/
├── app.py
├── recommender.py
├── requirements.txt
├── .gitignore
├── data/
│   └── movies.csv
├── tests/
│   └── test_recommender.py
└── docs/
    └── PROJECT_DOCUMENTATION.md
```

## Run it on Windows

1. Install Python 3.11 or newer.
2. Open PowerShell in this folder.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   python -m streamlit run app.py
   ```

6. Open the local address shown in the terminal, normally `http://localhost:8501`.

## Test the recommendation logic

```powershell
python -m unittest discover -s tests -p "test_*.py"
```

## Submission checklist

- Print `docs/PROJECT_DOCUMENTATION.md` as the hard copy.
- Include the complete source-code folder, including `data`, `tests`, and documentation.
- Do not include `.venv`, `__pycache__`, `reviews.db`, or passwords.
- Before uploading, replace the sample author name and roll number in the documentation.

## Future extension ideas

Add user accounts, a larger licensed dataset, poster images, collaborative filtering, an admin dashboard, deployment, and a public API after the college submission is complete.
