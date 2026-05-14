from fastapi import FastAPI

# Create FastAPI app
app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "Hello, FastAPI!"}

# About route
@app.get("/about")
def about():
    return {"info": "This is a basic FastAPI application"}

# Dynamic route
@app.get("/user/{name}")
def get_user(name: str):
    return {"user": name}