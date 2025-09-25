import pandas as pd
from neo4j import GraphDatabase


def load_and_clean_products(csv_url):
    df = pd.read_csv("data/products.csv")
    df = df.drop(columns=["shades","url"])

    # # Replace "not available" with None
    # df = df.apply(lambda col: col.map(lambda x: None if isinstance(x, str) and x.lower() == "not available" else x))

    # Convert concern column (string repr of list) to real Python list
    def parse_concern(val):
        if pd.isna(val) or val == "[]" or val is None:
            return []
        val = val.strip()
        val = val.strip("[]")  # remove [ ]
        val = val.replace("'", "")  # remove single quotes
        items = [item.strip() for item in val.split(",") if item.strip()]
        return items if items else None

    df["concern"] = df["concern"].apply(parse_concern)

    return df


