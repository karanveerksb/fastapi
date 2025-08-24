from fastapi import FastAPI
from pydantic import BaseModel
from typing import List,Optional

app=FastAPI()

temp_db:list=[]
class Course(BaseModel):
    id:int
    name:str
    price:float
    is_early_bird:Optional[bool]=None

@app.get("/")
def read_root():
    return {"greetings":"Welcome to LearnCodeOnline.org"}

@app.get("/courses")
def get_courses():
    return temp_db

@app.get("/courses/{course_id}")
def get_a_course(course_id:int):
    course=course_id-1
    return temp_db[course]

@app.post("/courses")
def add_course(course:Course):
    temp_db.append(course)
    return temp_db[-1]

@app.delete("/courses/{course_id}")
def delete_course(course_id:int):
    temp_db.pop(course_id-1)
    return {"task":"deletion successful"}