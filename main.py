# REST
# Representational State Transfer usign fastapis
from fastapi import Depends, FastAPI
from pydantic import BaseModel
from models import Product
from config import session,engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Hello mate"


Products = [
    Product(
        id=1, name="Product 1", description="Description 1", price=10.99, quantity=5
    ),
    Product(
        id=2, name="Product 2", description="Description 2", price=19.99, quantity=3
    ),
    Product(
        id=3, name="Product 3", description="Description 3", price=7.99, quantity=8
    ),
    Product(
        id=4, name="Product 4", description="Description 4", price=15.99, quantity=2
    ),
    Product(
        id=5, name="Product 5", description="Description 5", price=12.99, quantity=6
    ),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count()
    if count == 0: 
        for product in Products:
            db.add(database_models.Product(**product.model_dump()))
        
        db.commit()
init_db()  
    
    
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    # db = session()
    # db.query()
    db_products = db.query(database_models.Product).all()
    return db_products


@app.get("/products/{id}")
def get_prdouct_id(id: int, db: Session = Depends(get_db)):
    #for product in Products:
     #   if product.id == id:
      #      return product
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"

@app.post("/products")
def add_product(product:Product, db: Session = Depends(get_db)):
    # Products.append(product)
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product
#put and delete
@app.put("/products/{id}")
def update_product(id: int, product: Product,db: Session = Depends(get_db)):
    #for i in range(len(Products)):
     #   if Products[i].id == id:
      #      Products[i] = product
       #     return "product Added"
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
    else:
        return "product not found"        
@app.delete("/products/{id}")    
def delete(id:int,db: Session = Depends(get_db)):
    #for i in range(len(Products)):
     #   if Products[i].id == id:
      #      del Products[i]
       #     return "product deleted"
       
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"

    return "product not found"

