#task management API

from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

class Task(BaseModel):
    id:int
    name:str

tasks = []

app = FastAPI()

@app.get('/')
def home():
    return "Hello World"

@app.post('/task')
def create_task(tasks,task:Task):
    for t in tasks:
        if t['id'] == task.id:
            raise HTTPException(
                status_code=404,
                detail='The task id already exists'
            )

    tasks.append(task.model_dump())
    return {'message':'task created successfully'}

@app.get('/task')
def all_tasks():
    return {'task':tasks}

@app.get('/task/{task_id}')
def task_by_id(task_id:int,tasks):
    for task in tasks:
        if task['id'] == task_id:return {'task_id':task_id,'task_name':task['name']}
        else: 
            raise HTTPException(
                status_code=404,
                detail='task id not found'
            )
        

@app.delete('/task/{task_id}')
def delete_task(task_id:int,tasks):
    for task in tasks:
        if(task[id]==task_id):
            tasks.remove[task]
            return {"status":'task deleted'}
    else:
        raise HTTPException(
            status_code=404,
            detail='task not found'
        )

    