# 🎬 Movie Recommendation System

An interactive movie recommendation application built using Python, Streamlit, and Machine Learning. It recommends five movies similar to a user's selected movie using content-based filtering and cosine similarity.

## Features

- Interactive Streamlit web interface.
- Search and select movies from the available dataset.
- Content-based movie recommendations.
- Cosine similarity for measuring movie similarity.
- Generates recommendation models using CountVectorizer.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Pickle

## Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── create_model.py
├── model.py
├── tmdb_5000_movies.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Movie-Recommendation-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate the recommendation model

```bash
python create_model.py
```

This generates:

- movies.pkl
- similarity.pkl

These files are excluded from GitHub because they can be regenerated locally.

### 5. Run the application

```bash
streamlit run app.py
```

## How It Works

1. Loads movie titles and descriptions from the TMDB dataset.
2. Converts movie descriptions into numerical vectors using CountVectorizer.
3. Calculates cosine similarity between movies.
4. Identifies the five most similar movies.
5. Displays recommendations through the Streamlit interface.

## Recommendation Approach

**Content-Based Filtering:** Recommends movies based on similarities in their textual descriptions.

**CountVectorizer:** Converts movie descriptions into numerical feature vectors.

**Cosine Similarity:** Measures similarity between movie vectors to identify related movies.

## Author

Developed as a personal Machine Learning project.
