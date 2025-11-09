from fastapi import FastAPI, Query, Form
from pydantic import BaseModel

app = FastAPI()

# Basic endpoint
@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def set(user_id:int):
    return {f"how are you {user_id}"}

@app.get("/search")
def ser(q:str,limit:int=10):
    return {"query": q, "limit": limit}

from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    age: int

@app.post("/users")
def create_user(user: User):
    return {"message": f"Created user {user.name}"}