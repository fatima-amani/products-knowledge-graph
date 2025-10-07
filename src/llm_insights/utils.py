from collections import Counter
from enum import Enum
from typing import List, Dict, Any

def count_pos_neg(field: str, reviews: List[Dict[str, Any]]) -> Dict[str, int]:
        c = Counter(r.get("insight", {}).get(field, "neutral") for r in reviews)
        return {
            "positive": c.get("positive", 0),
            "negative": c.get("negative", 0)
        }

def aggregate_review_insights(reviews: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not reviews:
        return {
            "gifting_count": 0,
            "repeat_count": 0,
            "value_for_money": {"positive": 0, "negative": 0},
            "sentiment": {"positive": 0, "negative": 0},
            "appearance": {"positive": 0, "negative": 0},
            "fragrance": {"positive": 0, "negative": 0},
        }

    gifting_count = sum(1 for r in reviews if r.get("insight", {}).get("gifting_mentions", False))
    repeat_count = sum(1 for r in reviews if r.get("insight", {}).get("repeat_purchase", False))

    return {
        "gifting_count": gifting_count,
        "repeat_count": repeat_count,
        "value_for_money": count_pos_neg("value_for_money", reviews),
        "sentiment": count_pos_neg("sentiment",reviews),
        "appearance": count_pos_neg("appearance",reviews),
        "fragrance": count_pos_neg("fragrance",reviews),
    }


# Recursively convert Enums to strings
def serialize(obj):
    if isinstance(obj, Enum):
            return obj.value
    elif isinstance(obj, dict):
            return {k: serialize(v) for k, v in obj.items()}
    elif isinstance(obj, list):
            return [serialize(v) for v in obj]
    else:
            return obj