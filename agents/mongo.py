from langchain_mongodb import agent_toolkit
from mongo_db.db import get_mongo_client, get_db_schema, get_mongo_db
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from agents.utils import *


load_dotenv()

database = os.getenv("MONGO_DATABASE")

db = agent_toolkit.database.MongoDBDatabase(
    client=get_mongo_client(),
    database=database
)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
schema_tool = agent_toolkit.toolkit.InfoMongoDBDatabaseTool(db=db)
query_tool = agent_toolkit.toolkit.QueryMongoDBDatabaseTool(db=db)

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
        system_msg=get_system_prompt(schema_text),
        human_msg=user_query,
    )
    
    print("\n\n")
    print(f" Generated query: {result} \n\n")
    return result

# def validate_mongo_query(query):
#     schema_text = get_schema()

#     result = run_llm(
#         llm=llm,
#         pydantic_model=QueryValidationResult,
#         system_msg=get_query_checker_prompt(schema_text),
#         human_msg=f"Validate this: {query}"        
#     )

#     print(result)
#     return result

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
        return list(cursor)

    elif model.operation == "aggregate":
        return list(col.aggregate(model.pipeline or []))

    else:
        raise ValueError(f"Unsupported operation: {model.operation}")



query = generate_mongo_query("fetch all reviews for product id 2")
print(run_query(query))
# result = validate_mongo_query(query)

# if(result.get('isValid', False)) {
#     query_tool.
# }

# print(query_tool._run("db.products.find({ product_id: 1 })"))

