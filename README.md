# Task Manager API

A clean, production-ready REST API for managing tasks — built with FastAPI, 
SQLite, and JWT authentication. Register a user, log in, and start managing 
tasks through a fully secured, documented API in minutes.

## What's inside

- **FastAPI** — fast, modern Python framework with automatic docs generation
- **SQLAlchemy + SQLite** — simple but solid database layer, no setup needed
- **JWT Authentication** — stateless, secure auth that scales
- **bcrypt** — industry-standard password hashing
- **Uvicorn** — lightning-fast ASGI server

## What it can do

- Register and authenticate users securely
- Issue and verify JWT tokens on login
- Let each user create, view, edit, and delete their own tasks
- Protect every task route — no token, no access
- Serve an interactive API playground at `/docs` out of the box

## Get it running
```bash
git clone https://github.com/AmoiiKane/task-manager-api.git
cd task-manager-api
python3 -m venv venv && source venv/bin/activate
pip install fastapi uvicorn sqlalchemy bcrypt python-jose[cryptography] python-multipart
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs` and you're live.

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST | /register | Create a new account |
| POST | /login | Log in and get your token |
| GET | /tasks | List all your tasks |
| POST | /tasks | Create a new task |
| GET | /tasks/{id} | Get one task by ID |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Try it out

1. Hit `/register` with a username, email, and password
2. Log in via `/login` — grab the `access_token` from the response
3. Click **Authorize** on the `/docs` page and paste your token
4. Every task endpoint is now yours to use

## Notes

- Tasks are private — users can only see and manage their own
- Tokens expire after 30 minutes by default
- Built as a portfolio project — but structured to scale
