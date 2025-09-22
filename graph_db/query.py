clean_db_query = """
MATCH (n) DETACH DELETE n
"""

add_product_node_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/products.csv" AS row
MERGE (p:Product {product_id: row.product_id})
SET 
    p.name = CASE WHEN toLower(row.name) <> 'not available' THEN row.name END,
    p.current_price = CASE WHEN toLower(row.current_price) <> 'not available' THEN row.current_price END,
    p.original_price = CASE WHEN toLower(row.original_price) <> 'not available' THEN row.original_price END,
    p.discount = CASE WHEN toLower(row.discount) <> 'not available' THEN row.discount END,
    p.rating = CASE WHEN toLower(row.rating) <> 'not available' THEN row.rating END,
    p.ratings_count = CASE WHEN toLower(row.ratings_count) <> 'not available' THEN row.ratings_count END,
    p.country_of_origin = CASE WHEN toLower(row.country_of_origin) <> 'not available' THEN row.country_of_origin END,
    p.benefits = CASE WHEN toLower(row.benefits) <> 'not available' THEN row.benefits END,
    p.super_ingredients = CASE WHEN toLower(row.super_ingredients) <> 'not available' THEN row.super_ingredients END,
    p.make_up_finish = CASE WHEN toLower(row.make_up_finish) <> 'not available' THEN row.make_up_finish END,
    p.formulation = CASE WHEN toLower(row.formulation) <> 'not available' THEN row.formulation END,
    p.preference = CASE WHEN toLower(row.preference) <> 'not available' THEN row.preference END,
    p.skin_type = CASE WHEN toLower(row.skin_type) <> 'not available' THEN row.skin_type END,
    p.fragrance_family = CASE WHEN toLower(row.fragrance_family) <> 'not available' THEN row.fragrance_family END
"""

add_brand_node_with_relationship_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/product_brand.csv" AS row
MERGE (b:Brand {brand: row.brand})          
MERGE (p:Product {product_id: row.product_id}) 
MERGE (b)-[:SELLS]->(p)
"""

add_subcategory_with_relationship_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/product_sub_category.csv" AS row
MERGE (s:SubCategory {name: row.sub_category})          
MERGE (p:Product {product_id: row.product_id}) 
MERGE (s)-[:CONTAINS]->(p)
"""

add_category_with_relationship_query = """
LOAD CSV WITH HEADERS FROM "https://raw.githubusercontent.com/fatima-amani/product-data/main/category_subcategory.csv" AS row
MERGE (c:Category {name: row.category})          
MERGE (s:SubCategory {name: row.sub_category})          
MERGE (c)-[:CONTAINS_SUBCATEGORY]->(s)
"""
