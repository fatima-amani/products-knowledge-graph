from graph_db.query import *
from graph_db.db import *

def delete_data():
    try:   
        with get_session() as session:
            session.run(clean_db_query)
        print("Successfully Cleaned Database")
    except Exception as e:
        print(f"Error Deleting data: {e}")

def add_product_node():
    try:   
        with get_session() as session:
            session.run(add_product_node_query)
        print("Successfully added Products")
    except Exception as e:
        print(f"Error importing Products: {e}")

def add_brand_node():
    try:   
        with get_session() as session:
            session.run(add_brand_node_with_relationship_query)
        print("Successfully added Brands")
    except Exception as e:
        print(f"Error Adding Brands: {e}")

def add_subcategory():
    try:   
        with get_session() as session:
            session.run(add_subcategory_with_relationship_query)
        print("Successfully added sub categories")
    except Exception as e:
        print(f"Error Adding Sub categories: {e}")

def add_category():
    try:   
        with get_session() as session:
            session.run(add_category_with_relationship_query)
        print("Successfully added Category")

    except Exception as e:
        print(f"Error Adding Categories: {e}")

def load_graph_data():
    delete_data()
    add_product_node()
    add_brand_node()
    add_subcategory()
    add_category()

if __name__=="__main__":
    load_graph_data()