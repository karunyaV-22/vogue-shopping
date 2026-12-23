from fastapi import FastAPI

app = FastAPI(
    title="VOGUE Fashion Store",
    description="Fashion E-Commerce Management API",
    version="1.0"
)

# Temporary product database

products = {
    1: {
        "name": "Floral Summer Dress",
        "category": "Dresses",
        "price": 1499,
        "stock": 10
    },
    2: {
        "name": "Oversized White Shirt",
        "category": "Tops",
        "price": 999,
        "stock": 15
    },
    3: {
        "name": "Wide Leg Jeans",
        "category": "Jeans",
        "price": 1799,
        "stock": 8
    }
}


@app.get("/")
def home():
    return {"message": "Welcome to VOGUE Fashion Store"}

# Temporary product database

products = {
    1: {
        "name": "Floral Summer Dress",
        "category": "Dresses",
        "price": 1499,
        "stock": 10
    },
    2: {
        "name": "Oversized White Shirt",
        "category": "Tops",
        "price": 999,
        "stock": 15
    },
    3: {
        "name": "Wide Leg Jeans",
        "category": "Jeans",
        "price": 1799,
        "stock": 8
    }
}


# GET - View all products

@app.get("/products")
def get_products():
    return products


# GET - View one product

@app.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id in products:
        return products[product_id]

    return {"message": "Product not found"}
