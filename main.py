from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from pg8000.exceptions import DatabaseError
from db.utilities import get_all_restaurants, create_restaurant, delete_restaurant, change_area_id, get_area_details, get_restaurants_with_search_term_in_name
from db.base_models import Restaurant, UpdateArea

app = FastAPI()

# error handling
@app.exception_handler(DatabaseError)
def handle_db_error(request: Request, exception: DatabaseError):
    print(exception)
    msg = 'A database error occurred - please contact the adminstrator.'
    raise HTTPException(500, detail = msg) 

# GET /api
@app.get('/api')
def get_api():
    return {"message": "all ok "}

# GET /api/restaurants
@app.get('/api/restaurants')
def get_restaurants(search_term: str | None=None):
    if search_term:
        result = get_restaurants_with_search_term_in_name(search_term)
        if not result:
            raise HTTPException(status_code=404, detail="No matching restaurants found.")
    else:
        result = get_all_restaurants()
        if not result:
            raise HTTPException(status_code=404, detail="Empty - no restaurants added yet.")
    return {"restaurants": result}

# POST /api/restaurants
@app.post('/api/restaurants')
def add_new_restaurant(restaurant: Restaurant):
    return {"restaurant": create_restaurant(restaurant)}

# DELETE /api/restaurants/:restaurant_id
@app.delete('/api/restaurants/{restaurant_id}', status_code=204)
def delete_single_restaurant(restaurant_id: int):
    delete_restaurant(restaurant_id)

# PATCH /api/restaurants/:restaurant_id
@app.patch('/api/restaurants/{restaurant_id}')
def update_single_area_id(restaurant_id: int, update_area: UpdateArea):
    result = change_area_id(restaurant_id, update_area.area_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Restaurant doesn't exist.")
    return {"restaurant": result}

# GET /api/areas/:area_id/restaurants
@app.get('/api/areas/{area_id}/restaurants')
def get_single_area_details(area_id: int):
    result = get_area_details(area_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Area doesn't exist.")
    return {"area": result}


    





