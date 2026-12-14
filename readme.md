# Movie Recommender

A content-based movie recommender built in Python. It combines details about each movie, such as its genres, keywords, cast, director and overview, turns that text into vectors with CountVectorizer, and uses cosine similarity to find the closest matches. You pick a movie in the Streamlit app and it suggests similar ones.

## How to run
1. Download the dataset: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
2. Put the CSV files in the same folder as the notebook
3. pip install -r requirements.txt
4. Run all cells in the notebook (this creates the .pkl files)
5. streamlit run app.py
