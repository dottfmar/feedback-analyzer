from fastapi import FastAPI
from pydantic import BaseModel, Field

import examples
from utils import analyze_feedback_sentiment

app = FastAPI()


class Feedback(BaseModel):
    content: str = Field(examples=["This is amazing!"])


@app.post(
    "/analyze",
    summary="Feedback sentiment analysis",
    responses=examples.response,
    tags=["Feedback Sentiment Analysis"],
)
def analyze(feedback: Feedback):
    return analyze_feedback_sentiment(feedback.content)
