import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("Loading dataset...")

movies = pd.read_csv('tmdb_5000_movies.csv')

movies = movies[['title', 'overview']]
movies.dropna(inplace=True)

print("Vectorizing...")

cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(movies['overview']).toarray()

print("Creating similarity matrix...")

similarity = cosine_similarity(vectors)

print("Saving pickle files...")

pickle.dump(movies, open('movies.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("✅ movies.pkl & similarity.pkl created!")