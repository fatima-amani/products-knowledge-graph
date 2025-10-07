from mongo_db.db import get_mongo_db
from mongo_db.utils import clean_row
from dotenv import load_dotenv
import pandas as pd
import json
import os

def mongoimport(collection_name, payload):
    """ Imports a csv file at path csv_name to a mongo colection
    returns: count of the documants in the new collection
    """
    try:
        db = get_mongo_db()
        collection = db[collection_name]
        collection.insert_many(payload)
        print(f"Successfully Inserted Documents to {collection_name}")
    except Exception as e:
        print(f"Error Inserting Documents to {collection_name}: {e}")

def get_review():
    try:
        db = get_mongo_db()
        collection = db["reviews"]
        data = collection.find({})
        # data = collection.find({"insight": {"$exists": False}})
        # data = collection.find({"insight": {"$eq": None}})

        # print(f"Found missing insight in reviews: {len(list(data))}")
        return data
    except Exception as e:
        print(f"Error fetching all reviews: {e}")

def update_review(id, insight):
    try:
        db = get_mongo_db()
        collection = db["reviews"]
        collection.find_one_and_update(
            {"_id": id},            
            {"$set": {"insight": insight}},      
            return_document=True    
        )
    except Exception as e:
        print(f"Error updating document in reviews collection: {e}")

def get_products():
    try:
        db = get_mongo_db()
        collection = db["products"]
        data = collection.find({})
        return data
    except Exception as e:
        print(f"Error Fetching all Products: {e}")

def get_review_by_product(product_id):
    try:
        db = get_mongo_db()
        collection = db["reviews"]
        data = collection.find(
            {"product_id": product_id},
            {"_id": 0, "review_rating": 1, "review_title": 1, "review_text": 1, "insight": 1}
        )
        return list(data)  
    except Exception as e:
        print(f"Error fetching reviews for {product_id}: {e}")
        return []

def update_product(id, insight):
    try:
        db = get_mongo_db()
        collection = db["products"]
        data = collection.find_one_and_update(
            {"_id": id},            
            {"$set": {"insight": insight}},      
            return_document=True    
        )
    except Exception as e:
        print(f"Error updating document in Products collection: {e}")

    