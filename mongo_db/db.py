from pymongo import MongoClient
import os
from dotenv import load_dotenv
from collections import defaultdict

load_dotenv()

client = None
database = os.getenv("MONGO_DATABASE")

def get_mongo_db():
    global client
    try:
        if client is None:
            uri = os.getenv("MONGO_URL")
            client = MongoClient(uri)
            client.admin.command("ping")
            print("\nSuccessfully connected to mongo DB")
        return client[database]
    except Exception as e:
        print(f"Error connecting to mongo: {e}")

def get_mongo_client():
    global client
    try:
        if client is None:
            uri = os.getenv("MONGO_URL")
            client = MongoClient(uri)
            client.admin.command("ping")
            print("\nSuccessfully connected to mongo DB")
        return client
    except Exception as e:
        print(f"Error connecting to mongo: {e}")
        
def get_db_schema():
    db =  get_mongo_db()
    sample_size = 100
    db_schema = {}

    for coll_name in db.list_collection_names():
        schema = defaultdict(set)
        cursor = db[coll_name].find().limit(sample_size)
        for doc in cursor:
            for k, v in doc.items():
                schema[k].add(type(v).__name__)
        db_schema[coll_name] = {k: list(v) for k, v in schema.items()}

    return db_schema

   

def close_mongo_client():
    client.close()
