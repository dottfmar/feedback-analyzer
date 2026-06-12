# Feedback Sentiment Analyzer

A simple API that analyzes the sentiment of user feedback using a pre-trained Hugging Face transformer model.

---

## 🚀 Features

- Sentiment analysis using Hugging Face Transformers
- FastAPI REST API
- Automatic Swagger documentation
- Example request/response included
- Simple and clean architecture

---

## 🛠 Tech Stack

- Python 3.10+
- FastAPI
- Hugging Face Transformers
- Pydantic

---

## 📦 Installation

### 1. Clone repository

```bash
git clone https://github.com/dottfmar/feedback-analyzer.git
cd feedback-analyzer
```

### 2. Create virtual environment

```bash
uv venv
```
### 3. Activate environment
#### 3.1 Windows
```bash
.venv\Scripts\activate
```
#### 3.2 Linux/Mac
```bash
source .venv/bin/activate
```
### 4. Install dependencies
```bash
uv sync
```

### 5. Run the project
```bash
uv run uvicorn main:app --reload
```

> Server will start at: http://127.0.0.1:8000

---
### 📚 API Documentation

> FastAPI automatically generates Swagger UI: http://127.0.0.1:8000/docs

---
### 📌 Endpoints

#### Analyze feedback sentiment

#### POST `/analyze`

##### Request body

```json
{
  "content": "This is amazing!"
}
```

##### Response

```json
{
  "Feedback": "This is amazing!",
  "Sentiment": "POSITIVE",
  "Score": 0.9994
}
```

#### ⚠️ Validation error response example

If input is invalid:

```json
{
  "detail": [
    {
      "type": "string_type",
      "loc": ["body", "content"],
      "msg": "Input should be a valid string",
      "input": 2
    }
  ]
}
```
---
### 🧠 How it works

1. The API loads a pre-trained sentiment analysis model from Hugging Face
2. User sends text via POST request
3. The model analyzes the sentiment
4. API returns sentiment label and confidence score
---
### 📁 Project structure
```text
main.py        # FastAPI app
utils.py       # ML inference logic
examples.py    # API response examples for Swagger
```
