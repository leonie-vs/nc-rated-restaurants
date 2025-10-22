from fastapi import FastAPI
from db.utilities import get_all_restaurants, create_restaurant
from db.restaurant_class import Restaurant

app = FastAPI()

# GET /api
@app.get('/api')
def get_api():
    return {"message": "all ok "}

# GET /api/restaurants
@app.get('/restaurants')
def get_restaurants():
    return {"restaurants": get_all_restaurants()}

# POST /api/restaurants
@app.post('/api/restaurants')
def add_new_restaurant(restaurant: Restaurant):
    return {"restaurant": {create_restaurant(restaurant)}}







