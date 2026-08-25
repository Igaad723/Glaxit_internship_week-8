from fastapi import FastAPI

from model.sentiment_model import predict_sentiment
from model.confidence_filter import filter_prediction

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Week 8 Evaluation API is Running"
    }


@app.get("/health")
def health():
    return {
        "status": "OK"
    }


@app.post("/predict")
def predict(data: dict):

    text = data.get("text", "")

    sentiment, confidence = predict_sentiment(text)

    status = filter_prediction(sentiment, confidence)

    return {
        "text": text,
        "sentiment": sentiment,
        "confidence": confidence,
        "status": status
    }