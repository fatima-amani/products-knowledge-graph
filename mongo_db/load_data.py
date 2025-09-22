from mongo_db.db import get_mongo_db
from mongo_db.utils import clean_row
from dotenv import load_dotenv
import pandas as pd
import json
import os

load_dotenv()

flexible_schema = os.getenv("FLEXIBLE_SCHEMA","TRUE") == "TRUE"

def clean_db():
    try:
        db = get_mongo_db()
        collection_names = db.list_collection_names()
        for name in collection_names:
            result = db[name].delete_many({})
            print(f"Deleted {result.deleted_count} documents from collection '{name}'")
        print("\nSuccessfully cleaned MongoDB")
    except Exception as e:
        print(f"Error Cleaning MongoDB: {e}")


def mongoimport(collection_name, payload):
    """ Imports a csv file at path csv_name to a mongo colection
    returns: count of the documants in the new collection
    """
    try:
        db = get_mongo_db()
        collection = db[collection_name]
        collection.delete_many({})
        collection.insert_many(payload)
        print(f"Successfully Inserted {collection.count_documents({})} Documents to {collection_name}")
    except Exception as e:
        print(f"Error Inserting Documents to {collection_name}: {e}")

def load_products():
    data = pd.read_csv("data/products.csv")
    data = data[["product_id", "shades", "url","concern"]]
    payload = json.loads(data.to_json(orient='records'))

    if flexible_schema:
        payload = [clean_row(row) for row in payload]

    mongoimport("products",payload)

def load_reviews():
    data = pd.read_csv("data/reviews.csv")
    payload = json.loads(data.to_json(orient='records'))

    if flexible_schema:
        payload = [clean_row(row) for row in payload]

    mongoimport("reviews",payload)

def load_mongo_data():
    clean_db()
    load_products()
    load_reviews()

    