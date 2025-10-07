from mongo_db.crud import get_review, update_review, get_products, get_review_by_product, update_product
from llm_insights.llm import run_llm
from llm_insights.prompts import product_insight_prompt, review_insight_prompt
from llm_insights.models import ProductInsight, ReviewInsight
from llm_insights.utils import aggregate_review_insights
import time

def generate_review_insights():
    reviews = get_review()

    counter = 0
    for i,review in enumerate(reviews):
        try:
            # if i < 6400 or i > 7000:
            #     continue
            if review.get("insight") is not None:
                print(f"Skipping {i+1} review since it has insights")
                continue
            insight = run_llm(review_insight_prompt,{ "data": review}, ReviewInsight)
            update_review(review["_id"],insight)
            print(f"Extracted insight for review {i+1}")
        
            if counter % 5 == 0:
                # break
                time.sleep(20)
        except Exception as e:
            print(f"Skipping {i+1} review because of error !!!!!!! \n{e}")
            continue

def generate_product_insights():
    products = get_products()

    counter = 0
    for i,product in enumerate(products):
        try:
            # if i < 2000 or i % 2 != 0:
            #     continue
            if product.get("insight") is not None:
                print(f"Skipping {i+1} Product since it has insights")
                continue
            reviews = get_review_by_product(product["product_id"])
            reviews = list(reviews)            

            llm_insight = run_llm(product_insight_prompt,{ "data": reviews}, ProductInsight)
            aggregated_insights = aggregate_review_insights(reviews)
            insight = {**llm_insight, **aggregated_insights}

            update_product(product["_id"],insight)
            print(f"Extracted insight for Product {i+1}")

            if counter % 5 == 0:
                time.sleep(20)
        except Exception as e:
            print(f"Skipping {i+1} Product because of error !!!!!!! \n{e}")
            continue
        
def generate_insights():
    # generate_review_insights()
    generate_product_insights()
