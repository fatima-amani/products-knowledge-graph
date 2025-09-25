from agents.graph import graph_pipeline, get_graph_schema
from agents.mongo import mongo_pipeline, get_schema
from google.adk.agents import Agent
from prompts import get_agent_instruction

graph_schema = get_graph_schema()
mongo_schema = get_schema()

agent = Agent(
    name="product_recommender_agent",
    model="gemini-2.0-flash",
    description=(
        "Agent to recommend products based on user queries. Has access to graph DB and MongoDB querying tools."
    ),
    instruction= get_agent_instruction(graph_schema, mongo_schema),
    tools=[graph_pipeline, mongo_pipeline],
)


# Export for ADK
__all__ = ['agent']