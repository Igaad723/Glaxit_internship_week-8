from helpers.dataset import load_posts, save_results
from model.sentiment_model import predict_sentiment
from model.confidence_filter import filter_prediction
from model.error_analysis import analyze_results


def main():

    posts = load_posts()

    results = []

    for index, row in posts.iterrows():

        post = row["Post"]
        actual = row["Actual Sentiment"]

        sentiment, confidence = predict_sentiment(post)

        status = filter_prediction(sentiment, confidence)

        results.append(
            {
                "Post": post,
                "Actual Sentiment": actual,
                "Predicted Sentiment": sentiment,
                "Confidence": confidence,
                "Status": status
            }
        )

    save_results(results)

    analyze_results(results)


if __name__ == "__main__":
    main()