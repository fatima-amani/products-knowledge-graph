from graph_db.load_data import load_graph_data
from mongo_db.load_data import load_mongo_data
from mongo_db.db import close_mongo_client
from graph_db.db import close_driver
from llm_insights.insights import generate_insights


if __name__ == "__main__":
    # load_graph_data()
    # close_driver()


    # load_mongo_data()
    generate_insights()

    close_mongo_client()


    
