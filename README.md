# Adaptive Engine

A simple FastAPI-based starter project for an adaptive question/feedback engine.

## Getting Started

### 1) Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2) Configure environment

Copy `.env` and update any values if needed:

```bash
cp .env .env.local
```

### 3) Seed the database (optional)

```bash
python seed_questions.py
```

### 4) Run the app

```bash
uvicorn app.main:app --reload
```

### API Endpoints

- `GET /api/questions?level=beginner&limit=5` - List questions filtered by difficulty.
- `POST /api/feedback` - Submit feedback against a question.

## Notes

- `app/ai_service.py` is a placeholder; replace it with a real model integration (OpenAI, local LLM, etc.).
- `app/adaptive_engine.py` contains a simple selection strategy and should be extended for real adaptive behavior.
