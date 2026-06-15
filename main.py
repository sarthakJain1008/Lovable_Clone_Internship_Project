from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def root():
    return "First Project"


@app.get("/home")
def home():
    return "Welcome to home page"
    