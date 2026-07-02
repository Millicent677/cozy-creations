from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

products = [
    {
        "id": 1,
        "name": "Crochet Handbag",
        "price": 2500,
        "image": "images/bag.jpg"
    },
    {
        "id": 2,
        "name": "Crochet  Hat",
        "price": 1200,
        "image": "images/hat.jpg"
    },
    {
        "id": 3,
        "name": "Baby Blanket",
        "price": 3500,
        "image": "images/ baby blanket.jpg"
    },
    
    {
        "id": 4,
        "name": "Teddy Bear",
        "price": 2200,
        "image": "images/teddy bear.jpg"
    },
    {
        "id": 5,
        "name": "Crochet Cardigan",
        "price": 4200,
        "image": "images/cardigan.jpg"
    },
    {
        "id": 6,
        "name": "Laptop Sleeve",
        "price": 2800,
        "image": "images/laptop.jpg"
    },
    
    
    {
        "id": 7,
        "name": "Coasters Set",
        "price": 900,
        "image": "images/coasters.jpg"
    },
   
    
]

@app.get("/")
def home():
    return {
        "message": "Welcome to Millie's Crochet Shop!"
    }

@app.get("/products")
def get_products():
    return products
    