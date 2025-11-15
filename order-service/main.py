from fastapi import FastAPI

app = FastAPI()

@app.get("/orders")
def get_orders():
    return [
        {"orderId": 101, "product": "PlayStation 5"},
        {"orderId": 102, "product": "Laptop"}
    ]
