from sentence_transformers import SentenceTransformer, util

from model.config import MODEL_NAME

model = SentenceTransformer(MODEL_NAME)

labels = [
    "Positive",
    "Negative",
    "Neutral"
]

label_embeddings = model.encode(labels, convert_to_tensor=True)


def predict_sentiment(text):
    text_embedding = model.encode(text, convert_to_tensor=True)

    scores = util.cos_sim(text_embedding, label_embeddings)[0]

    best_index = scores.argmax().item()

    sentiment = labels[best_index]

    confidence = float(scores[best_index])

    return sentiment, round(confidence, 2)