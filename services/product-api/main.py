from fastapi import FastAPI

app = FastAPI(title="product-api")

products = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Mouse", "price": 25},
    {"id": 3, "name": "Keyboard", "price": 75},
    {"id": 4, "name": "Monitor", "price": 300}
]

@app.get("/health")
def health():
    return {"status": "ok", "service": "product-api"}

@app.get("/products")
def get_products():
    return {"products": products}
