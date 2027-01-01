from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name:str
    price:float

@app.get('/')
def read_root():
    return {"Hello world"}

@app.get('/item/{item_id}')
def return_item(item_id:int,q:str | None = None):
    return {"item_id":item_id,"q":q}

@app.put('/item/{item_id}')
def make_item(item_id:int,item:Item):
    return {'item_name':item.name,'item_id':item_id}

@app.post('/item/{item_id}')
def update_item(item_id:int,item:Item):
    return {'item_name':item.name,'price':item.price,'item_id':item_id}

