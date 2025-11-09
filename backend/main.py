from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def homepage():
    return "Welcome to my website!"

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id==1:
        return {"user_id": user_id, "name": "John"}
    elif user_id==2:
        return {"user_id": user_id, "name": "sam"}

@app.post("/users")
def create_user(user_data: dict):
    return {"message": "User created!"}
