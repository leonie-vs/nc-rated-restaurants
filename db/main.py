from fastapi import FastAPI
from utilities import get_api_response, get_all_restaurants

app = FastAPI()

# GET /api
@app.get('/api')
def get_api():
    return {"message": "all ok "}

# GET /api/restaurants
@app.get('/restaurants')
def get_restaurants():
    return {"restaurants": get_all_restaurants()}






