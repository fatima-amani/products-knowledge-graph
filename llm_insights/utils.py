from collections import Counter
from typing import List, Dict, Any, Optional

def aggregate_review_insights(reviews: List[Dict[str, Any]]) -> dict:
    if not reviews:
        return {
            "gifting": 0,
            "repeat_purchase": 0.0,
            "sentiment": "Mixed"
        }

    total_reviews = len(reviews)

    # 1. Gifting count (default False if missing)
    gifting_count = sum(1 for r in reviews if r.get("gifting_mentions", False))

    # 2. Repeat purchase percentage (default False if missing)
    repeat_count = sum(1 for r in reviews if r.get("repeat_purchase", False))
    repeat_percentage = round((repeat_count / total_reviews) * 100, 2)

    # 3. Sentiment aggregation (default "neutral" if missing)
    sentiments = [r.get("sentiment", "neutral") for r in reviews]
    sentiment_counter = Counter(sentiments)

    if sentiment_counter:
        most_common, _ = sentiment_counter.most_common(1)[0]
        if most_common in ["very_positive", "positive"]:
            overall_sentiment = "Mostly positive"
        elif most_common in ["very_negative", "negative"]:
            overall_sentiment = "Mostly negative"
        else:
            overall_sentiment = "Mixed"
    else:
        overall_sentiment = None

    return {
        "gifting": gifting_count,
        "repeat_purchase": repeat_percentage,
        "sentiment": overall_sentiment
    }
