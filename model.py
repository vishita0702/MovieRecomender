import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- LOAD DATASET ----------------
movies = pd.read_csv('https://raw.githubusercontent.com/ashishpatel26/Movies-Recommendation-System/master/tmdb_5000_movies.csv')

# Keep required columns
movies = movies[['id','title','overview','genres','keywords']]

movies.dropna(inplace=True)

# Convert text columns into single tags column
movies['tags'] = movies['overview']

# Vectorization
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(movies['tags']).toarray()

# Similarity matrix
similarity = cosine_similarity(vectors)

# ---------------- SAVE FILES ----------------
pickle.dump(movies, open('movies.pkl','wb'))
pickle.dump(similarity, open('similarity.pkl','wb'))

print("✅ Pickle files created successfully!")