# Text Summarizer API

A Django-based backend service that generates concise extractive summaries from long text inputs using Natural Language Processing (NLP) techniques with NLTK.

## Overview

This project implements a text summarization API that takes long-form text (200–1000 words) and produces a condensed summary of 3–5 sentences. It uses extractive summarization, which selects and ranks the most important sentences from the original text based on word frequency analysis.

### How It Works

1. **Text Preprocessing**: Tokenizes the input text into sentences and words
2. **Stopword Removal**: Filters out common words that don't contribute to meaning
3. **Frequency Analysis**: Calculates word frequencies and normalizes them
4. **Sentence Scoring**: Scores each sentence based on the frequency of important words
5. **Summary Generation**: Selects the top-ranked sentences to form the summary

## Features

- **REST API Endpoint**: `POST /summarize` for programmatic access
- **Web Interface**: Simple browser-based UI for easy testing
- **Input Validation**: Ensures text length is between 200–1000 words
- **Error Handling**: Comprehensive error responses for invalid inputs
- **Open-Source Only**: Uses free and open-source NLP tools (NLTK)
- **Docker Support**: Containerized deployment option

## Prerequisites

- Python 3.8 or higher
- Git (for cloning the repository)

## Setup

### Local Development

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/text-summarizer-api.git
   cd text-summarizer-api
   ```

2. **Create a Python virtual environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run database migrations** (required for Django):
   ```powershell
   python manage.py migrate
   ```

5. **Start the development server**:
   ```powershell
   python manage.py runserver 0.0.0.0:8000
   ```

The service will be available at `http://127.0.0.1:8000`.

### Docker Deployment

If you prefer Docker:

```powershell
docker build -t text-summarizer-api .
docker run -p 8000:8000 text-summarizer-api
```

## Usage

### Web Interface

Open `http://127.0.0.1:8000/` in your browser to access the simple web interface. Paste your text and click "Generate summary".

### API Usage

#### Endpoint
`POST /summarize`

#### Request Format
```json
{
  "text": "Your long text input here. This should be between 200 and 1000 words..."
}
```

#### Example Request (curl)
```bash
curl -X POST http://127.0.0.1:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Natural Language Processing (NLP) is a subfield of artificial intelligence that focuses on the interaction between computers and humans through natural language. The ultimate goal of NLP is to read, decipher, understand, and make sense of human language in a manner that is valuable. Modern NLP techniques leverage machine learning and deep learning to process and analyze large amounts of natural language data. Applications of NLP include machine translation, sentiment analysis, speech recognition, and text summarization. Text summarization is particularly useful for condensing long documents into shorter versions while preserving the most important information. Extractive summarization works by selecting and combining the most relevant sentences from the original text. This approach is simpler than abstractive summarization, which generates new sentences to capture the essence of the content."
  }'
```

#### Example Response
```json
{
  "summary": "Natural Language Processing (NLP) is a subfield of artificial intelligence that focuses on the interaction between computers and humans through natural language. Modern NLP techniques leverage machine learning and deep learning to process and analyze large amounts of natural language data. Applications of NLP include machine translation, sentiment analysis, speech recognition, and text summarization."
}
```

#### Python Example
```python
import requests

url = "http://127.0.0.1:8000/summarize"
data = {
    "text": "Your long text here..."
}

response = requests.post(url, json=data)
result = response.json()

print(result["summary"])
```

## Error Handling

The API returns appropriate HTTP status codes and error messages:

- **400 Bad Request**: Invalid input
  - `"Input text cannot be empty."`
  - `"Input text must contain at least 200 words."`
  - `"Input text must contain no more than 1000 words."`
  - `"Request body must be valid JSON."`

- **405 Method Not Allowed**: Wrong HTTP method
  - `"Only POST requests are allowed."`

## Project Structure

```
text-summarizer-api/
├── manage.py                 # Django management script
├── textsummarizer/           # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── summaryapi/               # Main Django app
│   ├── views.py              # API and UI views
│   ├── urls.py               # URL routing
│   ├── templates/            # HTML templates
│   └── apps.py
├── summarizer.py             # Core summarization logic
├── requirements.txt          # Python dependencies
├── Dockerfile                # Docker configuration
├── README.md                 # This file
└── .gitignore               # Git ignore rules
```

## Dependencies

- **Django 4.3.0**: Web framework
- **NLTK 3.9.0**: Natural Language Toolkit for text processing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open-source and available under the MIT License.

## Future Improvements

- Add support for abstractive summarization using transformer models
- Implement multilingual text processing
- Add user authentication and API rate limiting
- Include more advanced NLP features like keyword extraction
