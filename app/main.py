from click import argument
from pydantic_core.core_schema import counter_schema
from fastapi.openapi.utils import status_code_ranges
from typing import Optional, List
from fastapi.params import Body
from fastapi import FastAPI, Response, status, HTTPException, Depends
from pydantic import BaseModel
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
from . import models, schemas, utils
from .database import engine, get_db
from .routers import post, user, auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

while True:
    try:
        conn = psycopg2.connect(host="localhost", database="myapp", user="myuser",
        password="mysecretpassword", cursor_factory=RealDictCursor)
        curser = conn.cursor()
        print("Database connection was succesfull!")
        break
    except Exception as error:
        print("Connecting to database faild!")
        print("Error :", error)
        time.sleep(2)

my_post = [{"title": "welcome to fastapi udhith", "content": "post 1", "id":1},
            {"title":"welcome raj", "content":"post 2", "id":2}]


def find_post(id):
    for p in my_post:
        if p["id"] == id :
            return p

def find_index_post(id):
    for i , p in enumerate(my_post):
        if p['id'] == id :
            return i

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

# Route 1: Root URL
@app.get("/")
def root():
    return {"message": "Welcome to my API!"}


