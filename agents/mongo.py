from langchain_mongodb import agent_toolkit
from mongo_db.db import get_mongo_client, get_db_schema, get_mongo_db
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from agents.utils import *
from agents.models import *
from agents.prompts import *
from constants import AGENT_LLM_MODEL

load_dotenv()

database = os.getenv("MONGO_DATABASE")

db = agent_toolkit.database.MongoDBDatabase(
    client=get_mongo_client(),
    database=database
)

llm = ChatGoogleGenerativeAI(model=AGENT_LLM_MODEL)
schema_tool = agent_toolkit.toolkit.InfoMongoDBDatabaseTool(db=db)

def get_schema():
    db = get_mongo_db()

    collection_names = db.list_collection_names()
    schema = ""
    for collection in collection_names:
        schema += str(schema_tool._run(collection_names=collection))
    
    return schema

def generate_mongo_query(user_query):
    schema_text = get_schema()

    result = run_llm(
        llm=llm,
        pydantic_model=MongoQueryModel,
        system_msg=generate_mongo_query_prompt(schema_text),
        human_msg=user_query,
    )
    
    print("\n\n")
    print(f" Generated query: {result} \n\n")
    return result

def validate_mongo_query(query):
    schema_text = get_schema()

    result = run_llm(
        llm=llm,
        pydantic_model=QueryValidationResult,
        system_msg=get_query_checker_prompt(schema_text),
        human_msg=f"Validate this: {query}"        
    )

    print(result)
    return result.is_valid

def run_query(model: MongoQueryModel):
    db = get_mongo_db()
    col = db[model.collection]

    if model.operation == "find":
        cursor = col.find(model.filter, model.projection or {})
        if model.sort:
            cursor = cursor.sort(list(model.sort.items()))
        if model.skip:
            cursor = cursor.skip(model.skip)
        if model.limit:
            cursor = cursor.limit(model.limit)
        return [serialize(d) for d in cursor]

    elif model.operation == "aggregate":
        return [serialize(d) for d in col.aggregate(model.pipeline or [])]


    else:
        raise ValueError(f"Unsupported operation: {model.operation}")


def mongo_pipeline(user_query: str)-> List:
    """
    Query MongoDB with natural language. Returns raw JSON results.
    
    Args:
        user_query: Question about products, reviews, users, etc.
    
    Returns:
        Raw JSON data from MongoDB query.
    
    Example: "find reviews for product 2" -> [{"review": "Great product", "rating": 5}]
    """
    query = generate_mongo_query(user_query)
    is_valid = validate_mongo_query(query)
    if(is_valid):
        return run_query(query)
    
    return "Some error with mongo"

# print(mongo_pipeline("find good reviews of product id 2"))
