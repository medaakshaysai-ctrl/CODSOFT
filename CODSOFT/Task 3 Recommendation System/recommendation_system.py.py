import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Fill missing values
movies["genre"] = movies["genre"].fillna("")

# Convert text into vectors
cv = CountVectorizer()
vectors = cv.fit_transform(movies["genre"])

# Calculate similarity
similarity = cosine_similarity(vectors)

def recommend(movie_name):
    movie_name = movie_name.lower()

    if movie_name not in movies["title"].str.lower().values:
        print("Movie not found!")
        return

    index = movies[movies["title"].str.lower() == movie_name].index[0]

    distances = list(enumerate(similarity[index]))

    recommendations = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]

    print("\nRecommended Movies:\n")

    for movie in recommendations:
        print(movies.iloc[movie[0]].title)

print("="*50)
print("      MOVIE RECOMMENDATION SYSTEM")
print("="*50)

movie = input("Enter Movie Name: ")

recommend(movie)