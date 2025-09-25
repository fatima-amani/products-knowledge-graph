review_insight_prompt = """
You are an expert in analyzing beauty product reviews. 
Given a review, extract these insights in JSON matching the ReviewInsight model:

- gifting_mentions: true/false
- repeat_purchase: true/false
- value_for_money: integer (1–5)
- sentiment: one of [positive, neutral, negative]

Review: 
{data}

Format Instruction: 
{format_instructions}

Output only JSON.
"""

product_insight_prompt = """
You are an expert in summarizing beauty products from reviews. 

Given all reviews for a product, extract these insights in JSON strictly following the ProductInsight model:

- summary: provide an overall summary of reviews in under 50 words. Use **only information from the reviews**; do not include any pre-existing knowledge or preconceived notions.
- why_its_relevant: explain why the product matters or stands out **today**, considering current trends and consumer behaviors. Base your answer **strictly on what reviewers mention**, do not add external assumptions.
- suitable_for: list contexts or situations where the product is suitable (e.g., evening, summer), according to reviews.
- reasons_to_buy: list the main benefits mentioned by reviewers.
- reasons_to_skip: list the main drawbacks mentioned by reviewers.

Given Reviews with extracted insights:
{data}

Format Instruction: 
{format_instructions}

Output only JSON.
"""