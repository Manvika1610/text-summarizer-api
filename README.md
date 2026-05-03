# Text Summarizer API

A backend service that generates concise extractive summaries from long text inputs using NLTK.

## Features

- `POST /summarize` endpoint
- Accepts text input with 200–1000 words
- Returns a 3–5 sentence summary
- Uses open-source NLP tools only

## Setup

1. Create a Python virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run database migrations:

```powershell
python manage.py migrate
```

4. Start the API server:

```powershell
python manage.py runserver 0.0.0.0:8000
```

The service listens on `http://127.0.0.1:8000`.

## UI

Open `http://127.0.0.1:8000/` in your browser to use the simple summarization interface.

## API Usage

Request:

```bash
curl -X POST http://127.0.0.1:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Your long text here..."}'
```

Response:

```json
{
  "summary": "Generated summary here..."
}
```

## Error Handling

- Missing `text` field → HTTP 400
- Empty text → HTTP 400
- Text shorter than 200 words → HTTP 400
- Text longer than 1000 words → HTTP 400

## Optional Docker Deployment

Build and run with Docker:

```powershell
docker build -t text-summarizer-api .
docker run -p 8000:8000 text-summarizer-api
```
