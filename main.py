from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
  return {"message":"Welcome to my Page"}
# this is the example of routing
@app.get("/hello")
def hello():
  return {"message":"Hello! World"}
