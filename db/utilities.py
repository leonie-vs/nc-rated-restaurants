from db.connection import connect_to_db, close_db_connection
from db.base_models import Restaurant

# model to retrieve and format all restaurants
def get_all_restaurants():
    conn = connect_to_db()
    try:
        query = """
        SELECT 
            restaurants.restaurant_name, 
            restaurants.area_id, 
            restaurants.cuisine, 
            ROUND(AVG(COALESCE(ratings.rating,0)),2) AS average_rating, 
            restaurants.website
        FROM restaurants
        LEFT JOIN ratings ON restaurants.restaurant_id = ratings.restaurant_id
        GROUP BY restaurants.restaurant_name, restaurants.area_id, restaurants.cuisine, restaurants.website;
        """
        result = conn.run(query)
        
        if not result:
            return None
        
        dicts_list = []
        keys = [c['name'] for c in conn.columns]
        for restaurant in result:
            restaurant_dict = {k:v for (k,v) in zip(keys, restaurant)}
            dicts_list.append(restaurant_dict)
        return dicts_list
    finally:
        close_db_connection(conn)

# model to add a new restaurant
def create_restaurant(restaurant: Restaurant):
    conn = connect_to_db()
    try:
        query = """
        INSERT INTO restaurants (restaurant_name, area_id, cuisine, website)
        VALUES
        (:restaurant_name, :area_id, :cuisine, :website);
        """
        restaurant_dict = restaurant.model_dump()
        conn.run(query, **restaurant_dict)
        return restaurant_dict
    finally:
        close_db_connection(conn)

# model to delete restaurant with passed restaurant_id
def delete_restaurant(restaurant_id: int):
    conn = connect_to_db()
    try:
        query = """
        DELETE FROM restaurants 
        WHERE restaurant_id = :restaurant_id;
        """
        conn.run(query, restaurant_id=restaurant_id) 
    finally:
        close_db_connection(conn)

# model to change area_id of a specified restaurant
def change_area_id(restaurant_id: int, new_area_id: int):
    conn = connect_to_db()
    try:
        query = """
        UPDATE restaurants SET area_id = :new_area_id
        WHERE restaurant_id = :restaurant_id
        RETURNING *;
        """
        result = conn.run(query, restaurant_id=restaurant_id, new_area_id=new_area_id)

        if not result:
            return None
        
        row = result[0]
        keys = [c['name'] for c in conn.columns]
        updated = {k:v for (k,v) in zip(keys, row)}
        return updated
    
    finally:
        close_db_connection(conn)

# model to get details for a specified area
def get_area_details(area_id: int):
    conn = connect_to_db()
    try: 
        query = """
        SELECT
            areas.area_id, 
            areas.area_name, 
            COUNT(restaurants.restaurant_id) AS total_restaurants, 
            ARRAY_AGG(restaurants.restaurant_name) AS restaurants
        FROM restaurants
        JOIN areas ON restaurants.area_id = areas.area_id
        WHERE areas.area_id = :area_id
        GROUP BY areas.area_id, restaurants.area_id;
        """
        result = conn.run(query, area_id=area_id)

        if not result:
            return None
        
        row = result[0]
        keys = [c['name'] for c in conn.columns]
        area_dict = {k:v for (k,v) in zip(keys, row)}
        return area_dict

    finally:
        close_db_connection(conn)

# model to get all restaurants that have a given string in their name
def get_restaurants_with_search_term_in_name(search_term: str):
    conn = connect_to_db()
    try:
        query = """
        SELECT * 
        FROM restaurants 
        WHERE restaurants.restaurant_name ILIKE '%' || :search_term || '%';
        """
        result = conn.run(query, search_term=search_term)
        
        if not result:
            return None
        
        dicts_list = []
        keys = [c['name'] for c in conn.columns]
        for restaurant in result:
            restaurant_dict = {k:v for (k,v) in zip(keys, restaurant)}
            dicts_list.append(restaurant_dict)
        return dicts_list
        
    finally:
        close_db_connection(conn)


