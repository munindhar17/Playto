Playto – Community Feed Prototype

This project is a full-stack prototype of a community feed with threaded comments and a dynamic leaderboard, built as part of the Playto Engineering Challenge.

The focus of this project is backend correctness, data modeling, and concurrency safety, with a minimal frontend to demonstrate functionality.

Tech Stack

Backend

Django

Django REST Framework

Token Authentication

SQLite (default Django database)

Frontend

React (Create React App)

Plain CSS / inline styles (minimal by design)

Core Features
1. Community Feed

Text-based posts

Author information

Like count per post

2. Threaded Comments

Comments on posts

Replies to comments (nested, unlimited depth)

Implemented efficiently without N+1 queries

3. Likes & Karma System

Like a post → +5 karma

Like a comment → +1 karma

Double-like prevention using database constraints

Concurrency-safe using atomic transactions

4. Leaderboard

Top 5 users by karma

Counts only karma earned in the last 24 hours

Calculated dynamically from karma events (no cached counters)

Project Structure
Playto_Project/
 ├── backend/
 │   ├── core/
 │   │   ├── models.py
 │   │   ├── views.py
 │   │   ├── serializers.py
 │   │   └── urls.py
 │   ├── backend/
 │   │   ├── settings.py
 │   │   └── urls.py
 │   └── manage.py
 │
 └── frontend/
     ├── src/
     │   └── App.js
     └── package.json

How to Run the Project Locally
1. Backend Setup
cd backend
python -m venv venv
venv\Scripts\activate      # Windows
pip install django djangorestframework
pip install djangorestframework-authtoken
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

Authentication Flow (Simple Explanation)

User logs in via /api/login/

Backend returns a token

Frontend stores the token in memory

All API requests include:

Authorization: Token <token>


This token identifies the user for all protected APIs.

API Endpoints
Feature	Method	Endpoint
Login	POST	/api/login/
Feed	GET	/api/posts/
Comments	GET	/api/posts/{id}/comments/
Like post	POST	/api/posts/{id}/like/
Like comment	POST	/api/comments/{id}/like/
Leaderboard	GET	/api/leaderboard/

All endpoints (except login) require authentication.

Database Choice

SQLite is used for simplicity and fast local development.

The schema uses:

foreign keys

unique constraints

transactions

aggregation queries

All logic is fully compatible with PostgreSQL and can be migrated without code changes.

Design Decisions (In Simple Words)

Threaded comments are built in Python, not SQL, to avoid N+1 queries.

Karma is event-based, not stored as counters, to ensure correct 24-hour calculations.

Database constraints prevent double-likes, even under race conditions.

Frontend is intentionally minimal to keep focus on backend logic.

Notes on AI Usage

AI tools were used to speed up development, but all critical logic (aggregation, concurrency, recursive data handling) was reviewed and corrected manually to ensure correctness and explainability.

Final Note

This project prioritizes:

correctness over shortcuts

clarity over complexity

explainability over clever tricks

The frontend exists only to demonstrate that the backend works end-to-end.