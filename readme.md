# 🎬 CineAI - AI Powered Movie Recommendation System

## Overview

CineAI is an AI-powered movie recommendation system that helps users discover movies similar to their favorites using Machine Learning and Content-Based Filtering techniques.

The application integrates the TMDB API to provide movie posters, ratings, release dates, and movie descriptions in a modern Netflix-inspired interface.

---

## Features

* 🎬 AI-Powered Movie Recommendations
* 🖼️ Movie Posters via TMDB API
* ⭐ Movie Ratings
* 📅 Release Dates
* 📝 Movie Overviews
* 🔥 Modern Dashboard UI
* 🎨 Responsive Design
* ⚡ Fast Recommendation Engine

---

## Screenshots

### Home Screen

![Home](assets/home.png)

### Recommendations

![Recommendations](assets/recommendations.png)

### Dashboard

![Dashboard](assets/dashboard.png)

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Machine Learning

* Scikit-Learn
* CountVectorizer
* Cosine Similarity

### Data Sources

* TMDB 5000 Movies Dataset
* TMDB API

---

## Project Structure

Movie-Recommendation-System/

├── assets/

├── data/

├── app.py

├── model.py

├── config_example.py

├── requirements.txt

└── README.md

---

## Installation

### Clone Repository

git clone https://github.com/YOUR_USERNAME/Movie-Recommendation-System.git

### Install Dependencies

pip install -r requirements.txt

### Create Config File

Create a file named:

config.py

Add:

TMDB_API_KEY = "YOUR_TMDB_API_KEY"

### Run Application

streamlit run app.py

---

## Future Improvements

* Trending Movies Section
* Genre-Based Recommendations
* User Authentication
* Watchlist Feature
* Recommendation Analytics Dashboard

---

## Author

Indra Aditya

Built with ❤️ using Python, Machine Learning and TMDB API.
