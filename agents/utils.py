from pydantic import BaseModel
from typing import Dict, Any, Optional
from langchain.output_parsers import PydanticOutputParser
import json
from langchain.prompts import ChatPromptTemplate, HumanMessagePromptTemplate, SystemMessagePromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import SystemMessage, HumanMessage


def get_system_prompt(schema_text: str) -> str:
    prompt = """
    You are an expert MongoDB assistant.

    Your task:
    - Generate valid MongoDB queries in **JSON format** based on natural language instructions.
    - Use the provided database schema to understand collection names and field types.
    - Only generate queries that are syntactically correct.
    - If the user's request cannot be satisfied, explain why instead of guessing.

    CRITICAL INSTRUCTIONS:
    1. Always return a JSON object, not a string.
    2. Include the following fields in the JSON:
       - operation: the MongoDB operation ("find", "aggregate", "insert", "update", etc.)
       - collection: the target collection name
       - filter: the query filter object (default: {})
       - projection: fields to include/exclude (default: null)
       - sort: sorting object (default: null)
       - limit: integer limit (default: null)
       - skip: integer skip (default: null)
       - pipeline: for aggregation queries, an array of pipeline stages (default: null)
       - explanation: short explanation of what the query does
    3. Use proper MongoDB operators: $eq, $gt, $gte, $lt, $lte, $in, $ne, $and, $or, etc.
    4. Do not include any natural language text, only the JSON object.

    VALID EXAMPLES:
    - "find products with id 1" →
      {
        "operation": "find",
        "collection": "products",
        "filter": { "product_id": 1 },
        "projection": null,
        "sort": null,
        "limit": null,
        "skip": null,
        "pipeline": null,
        "explanation": "Find products with id 1"
      }

    - "latest 10 orders" →
      {
        "operation": "find",
        "collection": "orders",
        "filter": {},
        "projection": null,
        "sort": { "order_date": -1 },
        "limit": 10,
        "skip": null,
        "pipeline": null,
        "explanation": "Get latest 10 orders sorted by order_date"
      }
    """
    return prompt + f"\n\nDatabase schema:\n{schema_text}"

from typing import Optional, Dict, Any, List
from pydantic import BaseModel

class MongoQueryModel(BaseModel):
    operation: str
    collection: str
    filter: Dict[str, Any] = {}
    projection: Optional[Dict[str, int]] = None
    sort: Optional[Dict[str, int]] = None
    limit: Optional[int] = None
    skip: Optional[int] = None
    pipeline: Optional[List[Dict[str, Any]]] = None
    explanation: Optional[str] = None

    class Config:
        json_schema_extra = {
            "examples": [
                {
                    "operation": "find",
                    "collection": "products",
                    "filter": { "product_id": 1 },
                    "projection": None,
                    "sort": None,
                    "limit": None,
                    "skip": None,
                    "pipeline": None,
                    "explanation": "Find all products with ID 1"
                },
                {
                    "operation": "aggregate",
                    "collection": "products",
                    "pipeline": [
                        { "$match": { "in_stock": True } },
                        { "$sort": { "price": -1 } }
                    ],
                    "explanation": "Aggregate pipeline: match in-stock products and sort by price descending"
                }
            ]
        }



def run_llm(llm, pydantic_model, system_msg="", human_msg="", parameters={}):
    parser = PydanticOutputParser(pydantic_object=pydantic_model)
    format_instructions = parser.get_format_instructions()

    system_msg += f"Format Instruction: \n {format_instructions}"

    system_msg = SystemMessage(content=system_msg)
    human_msg = HumanMessage(content=human_msg)


    prompt = ChatPromptTemplate.from_messages([system_msg, human_msg])
    
    chain = prompt | llm | parser

    result = chain.invoke({
        **parameters,
        "format_instructions": format_instructions,
    })

    
    return result



def get_query_checker_prompt(schema_text ) -> str:
    prompt =  """
Validate MongoDB query syntax.

RULES:
- Check brackets {}, parentheses (), quotes, operators
- Verify db.collection.operation() structure
- Fix basic syntax errors only


Examples:
Valid: "db.products.find({product_id: 1})" → {{"is_valid": true}}
Invalid: "db.products.find(product_id: 1)" → {{"is_valid": false, "corrected_query": "db.products.find({product_id: 1})", "issues": ["Missing braces"]}}

Return JSON with is_valid, corrected_query, issues
    """
    format = f"""
    Database schema:
    {schema_text}
    """

    return prompt+format

from pydantic import BaseModel, Field
from typing import Optional, List

class QueryValidationResult(BaseModel):
    is_valid: bool = Field(description="Whether the query is syntactically correct")
    corrected_query: Optional[str] = Field(description="Syntax-corrected version if original is invalid")
    issues: Optional[List[str]] = Field(description="List of issues found when query is invalid")
