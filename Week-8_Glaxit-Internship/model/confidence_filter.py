from model.config import CONFIDENCE_THRESHOLD


def filter_prediction(sentiment, confidence):
    if confidence >= CONFIDENCE_THRESHOLD:
        status = "Accepted"
    else:
        status = "Uncertain"

    return status