from datetime import datetime

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "Hello from Render!",
        "author": "Абрамчук В.Ю.",
        "group": "362201",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Привет, {name}!"}
