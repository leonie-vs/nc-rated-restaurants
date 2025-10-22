from connection import connect_to_db, close_db_connection

# helper function to retrieve and format all restaurants
def get_all_restaurants():
    conn = connect_to_db()
    try:
        result = conn.run("SELECT * FROM restaurants")
        formatted = [dict(r) for r in result]
        return formatted
    finally:
        close_db_connection(conn)





