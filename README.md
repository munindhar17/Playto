Playto – Community Feed Prototype

A full-stack prototype of a community feed with threaded discussions, likes, and a 24-hour karma leaderboard, built as part of the Playto Engineering Challenge.

The project prioritizes correct data modeling, query efficiency, and concurrency safety, with a minimal frontend to demonstrate backend behavior clearly.

Tech Stack
Backend

Python

Django

Django REST Framework

Token Authentication

SQLite (default, easily swappable with PostgreSQL)

Frontend

React (Create React App)

Minimal inline styling (intentional)

Features
Community Feed

Text-based posts

Author information

Like count per post

Threaded Comments

Comments on posts

Replies to comments (nested, unlimited depth)

Efficient fetching without N+1 query issues

Likes & Karma

Like on a post → +5 karma

Like on a comment → +1 karma

Double-like prevention using database constraints

Concurrency-safe logic using atomic transactions

Leaderboard

Top 5 users by karma

Counts only karma earned in the last 24 hours

Calculated dynamically from karma events (no cached counters)

Project Structure
Playto_Project/
├── backend/
│   ├── backend/        # Project settings
│   ├── core/           # App: models, views, serializers
│   └── manage.py
│
├── frontend/
│   ├── src/
│   │   └── App.js      # Entire frontend logic
│   └── package.json
│
├── README.md
├── EXPLAINER.md
└── .gitignore

How to Run Locally
1. Backend Setup
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install django djangorestframework djangorestframework-authtoken django-cors-headers
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


Backend runs at:

http://127.0.0.1:8000

2. Frontend Setup
cd frontend
npm install
npm start


Frontend runs at:

http://localhost:3000
(or 3001 if 3000 is occupied)

Authentication Flow

User logs in via /api/login/

Backend returns a token

Frontend stores the token in memory

All protected requests include:

Authorization: Token <token>

API Endpoints
Method	Endpoint	Description
POST	/api/login/	Obtain auth token
GET	/api/posts/	Fetch feed
GET	/api/posts/{id}/comments/	Fetch threaded comments
POST	/api/posts/{id}/like/	Like a post
POST	/api/comments/{id}/like/	Like a comment
GET	/api/leaderboard/	Top 5 users (last 24h)

All endpoints (except login) require authentication.

Key Design Decisions

Threaded comments are assembled in Python from a single query to avoid recursive database calls.

Karma is event-based, not stored as counters, allowing accurate time-based aggregation.

Concurrency safety is enforced using unique constraints and atomic transactions.

Frontend is intentionally minimal to keep focus on backend correctness and clarity.

Notes on AI Usage

AI tools were used to accelerate development, but all non-trivial logic (aggregation queries, concurrency handling, recursive structures) was manually reviewed, debugged, and optimized to ensure correctness and explainability.
