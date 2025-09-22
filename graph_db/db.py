from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

URI = os.getenv("URI")
USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")
DATABASE = os.getenv("DATABASE")


driver = None 

def get_driver():
    global driver
    try:
        if driver is None:
            driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
            print("Successfully Connected to GraphDB")
        return driver
    except Exception as e:
        print(f"Error Connecting to Neo 4J: {e}")

def get_session():
    return get_driver().session(database=DATABASE)

def close_driver():
    global driver
    if driver is not None:
        driver.close()
