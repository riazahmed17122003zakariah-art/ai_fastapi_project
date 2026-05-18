from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def homw():
    return {"message":"AI API is running"}