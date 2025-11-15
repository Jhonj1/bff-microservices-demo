from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_users():
    return [
        {"id": 1, "name": "Jhon"},
        {"id": 2, "name": "Raquel"}
    ]
