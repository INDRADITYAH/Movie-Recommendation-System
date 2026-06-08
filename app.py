import streamlit as st
import pickle
import requests
from config import TMDB_API_KEY

st.set_page_config(
    page_title="CineAI",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.movie-card {
    border-radius: 15px;
    padding: 15px;
    background-color: #1c1c1c;
    margin-bottom: 20px;
}

h1 {
    text-align: center;
}

.poster {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Load Model ---------------- #

movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# ---------------- TMDB Functions ---------------- #

def fetch_poster(movie_title):

    try:

        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={movie_title}"

        data = requests.get(url).json()

        if len(data["results"]) == 0:
            return None

        poster_path = data["results"][0]["poster_path"]

        return "https://image.tmdb.org/t/p/w500" + poster_path

    except:
        return None


def fetch_details(movie_title):

    try:

        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={movie_title}"

        data = requests.get(url).json()

        if len(data["results"]) == 0:
            return None

        movie = data["results"][0]

        return {
            "rating": movie["vote_average"],
            "overview": movie["overview"],
            "release": movie["release_date"]
        }

    except:
        return None

# ---------------- Recommendation ---------------- #

def recommend(movie):

    index = movies[movies['title'] == movie].index[0]

    distances = similarity[index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies

# ---------------- Sidebar ---------------- #

st.sidebar.title("🎬 CineAI")

st.sidebar.markdown("""
### Features

✅ AI Recommendations

✅ Movie Posters

✅ Ratings

✅ Release Dates

✅ Movie Overviews

### Tech Stack

- Python
- Streamlit
- Scikit-Learn
- TMDB API
- NLP
""")

# ---------------- Header ---------------- #

st.title("🎬 CineAI Recommendation Engine")

st.markdown(
    "Discover your next favorite movie using Artificial Intelligence and Content-Based Recommendation."
)

# ---------------- Statistics ---------------- #

col1, col2, col3 = st.columns(3)

col1.metric("Movies", "4800+")
col2.metric("Recommendations", "Instant")
col3.metric("Powered By", "TMDB")

st.divider()

# ---------------- Dropdown ---------------- #

selected_movie = st.selectbox(
    "Search or Select a Movie",
    movies['title'].values
)

# ---------------- Button ---------------- #

if st.button("🚀 Generate Recommendations"):

    with st.spinner("Finding similar movies..."):

        recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    cols = st.columns(5)

    for idx, movie in enumerate(recommendations):

        poster = fetch_poster(movie)
        details = fetch_details(movie)

        with cols[idx]:

            if poster:
                st.image(poster)

            st.markdown(f"### {movie}")

            if details:

                st.write(f"⭐ {details['rating']}")

                st.write(f"📅 {details['release']}")

                st.caption(details['overview'][:120] + "...")