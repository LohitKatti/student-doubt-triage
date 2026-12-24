# Student Doubt Triage API

A beginner-friendly FastAPI project that accepts student questions and returns a structured doubt-triage response.

## Features

- REST API built using FastAPI
- Request and response validation using Pydantic
- Separate service layer for business logic
- Input validation for student questions and course levels
- Structured JSON responses
- Mock triage logic (LLM integration planned)

## Project Structure

```text
student-doubt-triage/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── service.py
├── .env.example
├── .gitignore
└── README.md
```

## Technologies

- Python
- FastAPI
- Pydantic
- Uvicorn

## Setup

Clone the repository:

```bash
git clone <your-repository-url>
cd student-doubt-triage
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install fastapi "uvicorn[standard]" pydantic httpx pytest
```

## Run the application

```bash
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/triage` | Triage a student's doubt |

## API Documentation

After starting the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Current Status

The current implementation uses mock triage logic. LLM integration, automated tests, logging, and production error handling are planned improvements.