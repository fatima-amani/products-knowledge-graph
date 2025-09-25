from pydantic import BaseModel, Field
from enum import Enum
from typing import List, Optional

class Sentiment(Enum):
    VERY_NEGATIVE = "very_negative"
    """The reviewer had a highly negative experience.
    Examples: 'caused breakouts', 'terrible texture', 'completely disappointed'"""

    NEGATIVE = "negative"
    """The reviewer disliked the product or found it below expectations.
    Examples: 'not long-lasting', 'fragrance too strong', 'underwhelming results'"""

    NEUTRAL = "neutral"
    """The reviewer had an average experience, neither strongly positive nor negative.
    Examples: 'okay for daily use', 'nothing special', 'works as expected'"""

    POSITIVE = "positive"
    """The reviewer liked the product and found it beneficial.
    Examples: 'good for sensitive skin', 'pleasant fragrance', 'satisfying results'"""

    VERY_POSITIVE = "very_positive"
    """The reviewer loved the product and highly recommends it.
    Examples: 'best purchase ever', 'amazing longevity', 'bought multiple times'"""

class ReviewInsight(BaseModel):
    gifting_mentions: bool = Field(description="Does the review suggest it is a good gifting option?")
    repeat_purchase: bool = Field(description="Does the review suggest repeat purchase?")
    value_for_money: int = Field(description="Reviewer’s perception of value for money on a scale of 1–5")
    sentiment: Sentiment = Field(..., description="Overall sentiment of the review")

class ProductInsight(BaseModel):
    summary: str = Field(
        description="Overall summary of reviews under 50 words",
        example="Most users found this shampoo nourishing and gentle on sensitive scalp."
    )
    why_its_relevant: Optional[str] = Field(
        description="Why the product matters or stands out (leave empty if not available), under 15 words",
        example="Contains natural ingredients that reduce irritation and dryness."
    )
    suitable_for: List[str] = Field(
        description="Situations or contexts where the product is suitable (leave empty if not available)",
        example=["Sensitive skin", "Daily use", "Gift for friends","Summer","Beach Vacation"]
    )
    reasons_to_buy: List[str] = Field(
        description="Key reasons to buy (leave empty if not available)",
        example=["Gentle formula", "Pleasant fragrance", "Good value for money"]
    )
    reasons_to_skip: List[str] = Field(
        description="Key reasons to skip (leave empty if not available)",
        example=["Expensive compared to alternatives", "Scent not long-lasting"]
    )
