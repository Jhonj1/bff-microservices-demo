from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import requests
import os

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta al frontend dentro del contenedor
FRONTEND_PATH = "/app/frontend-ui/index.html"


@app.get("/")
def serve_frontend():
    if os.path.exists(FRONTEND_PATH):
        return FileResponse(FRONTEND_PATH)
    return {"error": "index.html no encontrado dentro del contenedor"}


@app.get("/users")
def get_users():
    try:
        res = requests.get("http://user-service:8001/users")
        return res.json()
    except Exception as e:
        return {"error": str(e)}


@app.get("/orders")
def get_orders():
    try:
        res = requests.get("http://order-service:8002/orders")
        return res.json()
    except Exception as e:
        return {"error": str(e)}
