from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Xin chào từ ask-my-docs"}