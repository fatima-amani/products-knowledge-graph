from pydantic import BaseModel, ConfigDict, Field
from enum import Enum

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
    gifting_mentions: bool = Field(description="Does the review Suggest it is a good gifting option")
    repeat_purchase: bool = Field(description="Does the review sugest repeat purchase")
    value_for_money: str = Field(description="Does the review suggest value for money")
    sentiment: Sentiment = Field(..., description="Sentiment of the review, derived from text analysis")

# insights: {
#     overall: text
#     why_its_relevant: text
#     suitable_for: [] 	  // eg: evening, summer 
#     reasons_to_buy: [] 
#     reasons_to_skip: []
#   }

class ProductInsight(BaseModel):
    summary: str = Field(description="Overall summary of reviews")
    why_its_relevant: str = Field(description="Why product is relevant according to reveiws (leave empty if not available)")
    suitable_for: list[str] = Field(description="where the product is Suitable (leave empty if not available)")
    reasons_to_buy: list[str] = Field(description="reasons to buy (leave empty if not available)")
    reasons_to_skip: list[str] = Field(description="reasons to buy (leave empty if not available)")