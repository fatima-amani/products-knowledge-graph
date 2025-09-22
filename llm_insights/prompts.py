review_insight_prompt = """
You are an expert in analyzing beauty product reviews. 
Given a review, extract these insights in JSON matching the ReviewInsight model:

- gifting_mentions: true/false
- repeat_purchase: true/false
- value_for_money: string (low, medium, high)
- sentiment: one of [very_negative, negative, neutral, positive, very_positive]

Review: 
{data}

Format Instruction: 
{format_instructions}

Output only JSON.
"""

product_insight_prompt = """
You are an expert in summarizing beauty products from reviews.
Given all reviews for a product, extract these insights in JSON matching the ProductInsight model:

- summary: overall summary of reviews
- why_its_relevant: why the product matters or stands out
- suitable_for: list contexts (e.g., evening, summer)
- reasons_to_buy: list of reasons
- reasons_to_skip: list of reasons

Given Reviews with extracted insights:
{data}

Format Instruction: 
{format_instructions}

Output only JSON.
"""
