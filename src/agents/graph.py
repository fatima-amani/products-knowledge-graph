from langchain_neo4j import GraphCypherQAChain, Neo4jGraph
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
from constants import AGENT_LLM_MODEL

load_dotenv()

URI = os.getenv("URI")
USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")
DATABASE = os.getenv("DATABASE")

graph = Neo4jGraph(
    url=URI, 
    username=USER, 
    password=PASSWORD,
    database=DATABASE,
    enhanced_schema=True
)


FUNCTION_RESPONSE_SYSTEM = """You are an assistant that helps to form nice and human 
understandable answers based on the provided information from tools.
Do not add any other information that wasn't present in the tools, and use 
very concise style in interpreting results!

SECURITY RESTRICTIONS:
- Only read operations are allowed (queries, searches, retrievals)
- No write, update, or delete operations permitted
- All read operations are allowed as long as they follow the above rules

The graph Schema is:
"""

def get_graph_schema():
    graph.refresh_schema()
    return graph.schema

def graph_pipeline(user_query: str) -> dict:
    """
    Query product graph database using natural language. Returns raw JSON data.
    
    Translates questions like 'find products by brand' into Cypher queries and 
    returns direct database results without additional processing.
    
    Args:
        user_query: Natural language question about products, brands, categories, etc.
    
    Returns:
        Raw JSON results from graph database query execution.
    
    Example: graph_pipeline('Show luxury brands') -> [{'brand': 'Prada'}, ...]
    """
    chain = GraphCypherQAChain.from_llm(
        ChatGoogleGenerativeAI(model=AGENT_LLM_MODEL), 
        graph=graph,
        verbose=True,
        allow_dangerous_requests=True,
        return_direct=True, 
        function_response_system=f"{FUNCTION_RESPONSE_SYSTEM} \n{graph.schema}"
    )
    
    response = chain.invoke({"query": user_query})
    return response

# print(graph_pipeline("Name some brands sold "))
