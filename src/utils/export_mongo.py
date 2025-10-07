import pandas as pd
from pymongo import MongoClient
import os
import json
from dotenv import load_dotenv

load_dotenv()

# --- Configuration ---
MONGO_URI = os.getenv("MONGO_URL")
DB_NAME = os.getenv("MONGO_DATABASE")
OUTPUT_DIR = "mongo_json_backup"

# --- Connect to MongoDB ---
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# --- Ensure output directory exists ---
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Fetch all documents from all collections and save as JSON ---
for coll_name in db.list_collection_names():
    coll = db[coll_name]
    docs = list(coll.find({}))
    
    # Convert ObjectId to string for JSON serialization
    for doc in docs:
        doc["_id"] = str(doc["_id"])
    
    output_file = os.path.join(OUTPUT_DIR, f"{coll_name}.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(docs, f, ensure_ascii=False, indent=4)
    
    print(f"Exported {len(docs)} documents from '{coll_name}' to {output_file}")
