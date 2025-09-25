from graph_db.query import *
from graph_db.db import *
from graph_db.utils import load_and_clean_products

def delete_data():
    try:
        with get_session() as session:
            session.execute_write(lambda tx: tx.run(clean_db_query))
        print("Successfully Cleaned Neo4J Database")
    except Exception as e:
        print(f"Error Deleting data: {e}")


def add_product_node():
    try:
        csv_url = "https://raw.githubusercontent.com/fatima-amani/product-data/main/products.csv"
        df = load_and_clean_products(csv_url)

        def insert_products(tx, df):
            for _, row in df.iterrows():
                props = row.to_dict()
                tx.run(add_product_node_query, product_id=row["product_id"], props=props)

        with get_session() as session:
            session.execute_write(insert_products, df)

        print("Successfully added products to Neo4J")
    except Exception as e:
        print(f"Error importing Products: {e}")


def add_brand_node():
    try:
        with get_session() as session:
            session.execute_write(lambda tx: tx.run(add_brand_node_with_relationship_query))
        print("Successfully added Brands to Neo4J")
    except Exception as e:
        print(f"Error Adding Brands: {e}")


def add_subcategory():
    try:
        with get_session() as session:
            session.execute_write(lambda tx: tx.run(add_subcategory_with_relationship_query))
        print("Successfully added sub categories to Neo4J")
    except Exception as e:
        print(f"Error Adding Sub categories: {e}")


def add_category():
    try:
        with get_session() as session:
            session.execute_write(lambda tx: tx.run(add_category_with_relationship_query))
        print("Successfully added Category to Neo4J")
    except Exception as e:
        print(f"Error Adding Categories: {e}")


def load_graph_data():
    # delete_data()
    # add_product_node()
    add_brand_node()
    add_subcategory()
    add_category()
