clean_db_query = """
MATCH (n) DETACH DELETE n
"""

add_product_node_query = """
MERGE (p:Product {product_id: $product_id})
SET p += $props
"""

add_brand_node_with_relationship_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/product_brand.csv" AS row
MERGE (b:Brand {brand: row.brand})          
MERGE (p:Product {product_id: toInteger(row.product_id)}) 
MERGE (b)-[:SELLS]->(p)
"""

add_subcategory_with_relationship_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/product_sub_category.csv" AS row
MERGE (s:SubCategory {name: row.sub_category})          
MERGE (p:Product {product_id: toInteger(row.product_id)}) 
MERGE (s)-[:CONTAINS]->(p)
"""

add_category_with_relationship_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/category_subcategory.csv" AS row
MERGE (c:Category {name: row.category})          
MERGE (s:SubCategory {name: row.sub_category})          
MERGE (c)-[:CONTAINS_SUBCATEGORY]->(s)
"""
