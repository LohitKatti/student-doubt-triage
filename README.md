# Student Doubt Triage API

A FastAPI-based project that accepts student questions and returns a structured doubt-triage response. The API identifies the topic, difficulty level, possible concept gap, and suggests a response to help the student.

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
git clone https://github.com/LohitKatti/student-doubt-triage.git
cd student-doubt-triage
```

Create and activate a virtual environment:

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

## Example API Request

**POST /triage**

```json
{
  "question": "Why is my machine learning model overfitting?",
  "course_level": "beginner"
}
```

## Example API Response

```json
{
  "topic": "overfitting",
  "difficulty": "beginner",
  "concept_gap": "generalization and train/test performance",
  "suggested_reply": "Your model may be memorizing training data. Try limiting tree depth and using cross-validation.",
  "follow_up_question": "What are your train and test scores?",
  "confidence": 0.86,
  "needs_human_review": false
}
```

## Design Decisions

**1. Pydantic for validation**

Pydantic validates incoming request data and ensures the API returns responses in the expected structure. It also helps reject invalid inputs before they reach the business logic.

**2. Separate service layer**

The API routes are kept in `main.py`, while the actual triage logic is handled in `service.py`. This separation makes the code easier to maintain, test, and extend.

**3. Mock implementation first**

The initial implementation uses mock triage logic instead of directly integrating an LLM. This helps establish and test the API structure, request validation, response format, and service layer before adding an external LLM dependency.

## API Documentation

After starting the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Current Status

The current implementation uses mock triage logic.

Planned improvements:

- LLM integration
- Automated tests using pytest
- Logging and error handling
- Configuration management
- Production-ready API improvements