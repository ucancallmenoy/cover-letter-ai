# Cover Letter AI

FastAPI backend that generates customized cover letters using NLP keyword extraction, semantic skill matching, and intelligent resume scoring.

---

## Tech Stack

- Python 3.11+
- FastAPI
- Pydantic v2
- Jinja2
- python-dotenv
- Uvicorn

## How It Works

The system uses **Natural Language Processing (NLP)** to intelligently match job requirements with applicant skills:

1. **Keyword Extraction** — Parses job descriptions to identify relevant keywords (lowercase normalization, stopword removal, frequency analysis)
2. **Skill Matching** — Compares extracted keywords against submitted skills using semantic matching
3. **Score Computation** — Calculates match percentage (0-100) based on skill-keyword overlap
4. **Template Rendering** — Dynamically selects and renders the appropriate cover letter tone using Jinja2

## Project Structure

```
cover-letter-ai/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── settings.py
│   │   ├── logging_config.py
│   │   └── exceptions.py
│   ├── models/
│   │   ├── request.py
│   │   └── response.py
│   ├── services/
│   │   ├── generator_service.py
│   │   ├── keyword_service.py
│   │   └── scoring_service.py
│   ├── templates/
│   │   ├── professional.txt
│   │   ├── confident.txt
│   │   └── minimalist.txt
│   ├── utils/
│   │   └── text_utils.py
│   └── api/
│       ├── routes.py
│       └── dependencies.py
├── .env
├── requirements.txt
├── Dockerfile
└── README.md
```

## Setup

### 1. Clone & create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

Create a `.env` file in the project root:

```dotenv
APP_NAME=Cover Letter AI
APP_VERSION=1.0.0
DEBUG=false
LOG_LEVEL=INFO
DEFAULT_TONE=professional
TOP_N_KEYWORDS=10
```

### 4. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

- Swagger docs: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Docker

```bash
docker build -t cover-letter-ai .
docker run -p 8000:8000 --env-file .env cover-letter-ai
```

## API Endpoints

### `GET /health`

Returns application health status.

### `POST /generate`

Generate a tailored cover letter.

## Example `curl` Command

```bash
curl -X POST http://127.0.0.1:8000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Jane Doe",
    "email": "jane.doe@example.com",
    "position": "Senior Backend Engineer",
    "company": "Acme Corp",
    "years_experience": 5,
    "skills": ["python", "fastapi", "docker", "postgresql", "rest apis"],
    "achievement": "Led migration to microservices reducing latency by 40%",
    "job_description": "We are looking for a Python developer with experience in FastAPI, Docker, Kubernetes, and PostgreSQL to build scalable REST APIs.",
    "tone": "professional"
  }'
```

### Example Response

```json
{
  "cover_letter": "Dear Hiring Manager, ...",
  "match_score": 80,
  "missing_keywords": ["kubernetes", "scalable"]
}
```

## Available Tones

| Tone          | Description                         |
|---------------|-------------------------------------|
| professional  | Formal, traditional cover letter    |
| confident     | Bold, assertive tone                |
| minimalist    | Short and direct                    |

## License

MIT
