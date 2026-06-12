from transformers import pipeline

analyzer = pipeline("sentiment-analysis")


def analyze_feedback_sentiment(feedback: str) -> dict:
    result = analyzer(feedback)[0]

    return {
        "Feedback": feedback,
        "Sentiment": result.get("label"),
        "Score": result.get("score"),
    }
