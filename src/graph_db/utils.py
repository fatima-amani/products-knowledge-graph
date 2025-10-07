import pandas as pd
from neo4j import GraphDatabase


def load_and_clean_products(csv_path):
    df = pd.read_csv(csv_path)
    # df = df.drop(columns=["shades"])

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

    def parse_shades(val):
        if pd.isna(val) or val == "[]" or val is None:
            return []
        val = val.strip()
        val = val.strip("[]")  # remove [ ]
        val = val.replace("'", "")  # remove quotes
        # Split by ; (since your shades are stored like 'shade1;shade2')
        items = [item.strip() for item in val.split(";") if item.strip()]
        return items if items else None

    df["shades"] = df["shades"].apply(parse_shades)

    return df


