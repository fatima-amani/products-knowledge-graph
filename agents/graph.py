from langchain_neo4j import GraphCypherQAChain, Neo4jGraph
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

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

graph.refresh_schema()

chain = GraphCypherQAChain.from_llm(
    ChatGoogleGenerativeAI(model="gemini-2.5-flash"), graph=graph, verbose=True, allow_dangerous_requests=True
)

# print(graph.schema)
chain.invoke({"query": f"name products by prada, {graph.schema}"})

