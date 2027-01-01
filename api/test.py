from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"Hello world"}

@app.get('/item/{item_id}')
def return_item(item_id:int,q:str | None = None):
    return {"item id":item_id,"q":q}