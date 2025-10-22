from db.connection import connect_to_db, close_db_connection
from db.restaurant_class import Restaurant

# helper function to retrieve and format all restaurants
def get_all_restaurants():
    conn = connect_to_db()
    try:
        query = "SELECT * FROM restaurants;"
        result = conn.run(query)
        dicts_list = []
        keys = [c['name'] for c in conn.columns]
        for restaurant in result:
            dict = {k:v for (k,v) in zip(keys, restaurant)}
            dicts_list.append(dict)
        return dicts_list
    finally:
        close_db_connection(conn)

# helper function to add a new restaurant
def create_restaurant(restaurant: Restaurant):
    conn = connect_to_db()
    try:
        query = """
        INSERT INTO restaurants (restaurant_name, area_id, cuisine, website)
        VALUES
        (:restaurant_name, :area_id, :cuisine, :website)
        """
        restaurant_dict = restaurant.model_dump()
        conn.run(query, **restaurant_dict)
        return restaurant_dict
    finally:
        close_db_connection(conn)

# helper function to delete restaurant with passed restaurant_id
def delete_restaurant(restaurant_id : int):
    conn = connect_to_db()
    try:
        query = """
        DELETE FROM restaurants 
        WHERE restaurant_id = :restaurant_id
        """
        conn.run(query, restaurant_id=restaurant_id) 
    finally:
        close_db_connection(conn)




