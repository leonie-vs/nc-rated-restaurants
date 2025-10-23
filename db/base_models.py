from pydantic import BaseModel

class Restaurant(BaseModel):
    restaurant_name: str
    area_id: int
    cuisine: str
    website: str

class UpdateArea(BaseModel):
    area_id: int
    

