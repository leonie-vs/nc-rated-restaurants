from connection import connect_to_db, close_db_connection
from restaurant_class import Restaurant

# helper function to retrieve and format all restaurants
def get_all_restaurants():
    conn = connect_to_db()
    try:
        query = "SELECT * FROM restaurants;"
        result = conn.run(query)
        formatted = [dict(r) for r in result]
        return formatted
    finally:
        close_db_connection(conn)

# helper function to add a new restaurant
def create_restaurant(restaurant: Restaurant):
    conn = connect_to_db
    try:
        query = """
        INSERT INTO restaurants (restaurant_name, area_id, cuisine, website)
        VALUES
        (:restaurant_name, :area_id, :cuisine, :website)
        """
        restaurant_dict = restaurant.model_dump()
        result = conn.run(query, **restaurant_dict)
        return result
    finally:
        close_db_connection(conn)


