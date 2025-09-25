from pydantic import BaseModel, Field
from enum import Enum
from typing import List, Optional

from enum import Enum
from pydantic import BaseModel, Field

class SentimentRating(Enum):
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    POSITIVE = "positive"

    # Field-specific examples/descriptions
    _field_examples = {
        "NEGATIVE": {
            "sentiment": "The reviewer disliked the product. Examples: 'not long-lasting', 'fragrance too strong', 'underwhelming results'",
            "appearance": "The product appearance was disappointing. Examples: 'looks cheap', 'packaging damaged', 'color not as expected'",
            "fragrance": "The fragrance was unpleasant. Examples: 'too strong', 'offensive smell', 'lingering bad odor'",
            "value_for_money": "The product is overpriced or not worth the cost. Examples: 'too expensive', 'not worth the price', 'overpriced for quality'"
        },
        "NEUTRAL": {
            "sentiment": "The reviewer had an average experience. Examples: 'okay for daily use', 'nothing special', 'works as expected'. If nothing is specifically mentioned, consider it neutral.",
            "appearance": "The product appearance is acceptable. Examples: 'fine packaging', 'color as expected', 'standard design'. If nothing is mentioned about appearance, consider it neutral.",
            "fragrance": "The fragrance was neither good nor bad. Examples: 'mild', 'neutral scent', 'acceptable smell'. If fragrance is not mentioned, consider it neutral.",
            "value_for_money": "The product is reasonably priced. Examples: 'fair price', 'average value', 'acceptable cost'. If nothing is mentioned about price, consider it neutral."
        },
        "POSITIVE": {
            "sentiment": "The reviewer liked the product and found it beneficial. Examples: 'good for sensitive skin', 'pleasant fragrance', 'satisfying results'",
            "appearance": "The product appearance was pleasing. Examples: 'premium look', 'nice packaging', 'color matches expectations'",
            "fragrance": "The fragrance was pleasant. Examples: 'pleasant scent', 'not overpowering', 'nice lingering aroma'",
            "value_for_money": "The product is excellent value for money. Examples: 'great value', 'worth every penny', 'good quality for the price'"
        }
    }

    def description_for_field(self, field_name: str) -> str:
        """Return a field-specific description/example for this enum member."""
        return self._field_examples[self.name].get(field_name, "")


# Pydantic model using the common enum
class ReviewInsight(BaseModel):
    gifting_mentions: bool = Field(description="Does the review suggest it is a good gifting option?")
    repeat_purchase: bool = Field(description="Does the review suggest repeat purchase?")
    sentiment: SentimentRating = Field(..., description="Overall sentiment of the review")
    appearance: SentimentRating = Field(..., description="Reviewer’s perception of the product's appearance")
    fragrance: SentimentRating = Field(..., description="Reviewer’s perception of the fragrance")
    value_for_money: SentimentRating = Field(..., description="Reviewer’s perception of value for money")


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
