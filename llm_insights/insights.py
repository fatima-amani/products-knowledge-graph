from mongo_db.crud import get_review, update_review, get_products, get_review_by_product, update_product
from llm_insights.llm import run_llm
from llm_insights.prompts import product_insight_prompt, review_insight_prompt
from llm_insights.models import ProductInsight, ReviewInsight
import json
import time

def generate_review_insights():
    reviews = get_review()

    counter = 0
    for i,review in enumerate(reviews):
        if review.get("insight") is not None:
            print(f"Skipping {i+1} review since its already has insights")
            continue
        insight = run_llm(review_insight_prompt,{ "data": review}, ReviewInsight)
        update_review(review["_id"],insight)
        print(f"Extracted insight for {i+1} review")
        
        if counter % 5 == 0:
            time.sleep(20)

def generate_product_insights():
    products = get_products()

    counter = 0
    for i,product in enumerate(products):
        if product.get("insight") is not None:
            print(f"Skipping {i+1} Product since its already has insights")
            continue
        reviews = get_review_by_product(product["product_id"])
        reviews = list(reviews)
        insight = run_llm(product_insight_prompt,{ "data": reviews}, ProductInsight)
        update_product(product["_id"],insight)
        print(f"Extracted insight for {i+1} Product")

        if counter % 5 == 0:
            time.sleep(20)
        

def generate_insights():
    generate_review_insights()
    generate_product_insights()
