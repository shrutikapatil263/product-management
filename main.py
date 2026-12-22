
from fastapi import  Depends,FastAPI
from models import product
from database import Session,engine,get_db
import database_models
from sqlalchemy.orm import Session  as DBSession
from fastapi.responses import FileResponse
app = FastAPI()
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return FileResponse("index.html")


products = [
    product(id=1, name="tab", description="tab budget", price=21, quantity=7),
    product(id=2, name="phone", description="phone budget", price=27, quantity=8),
    product(id=3, name="laptop", description="laptop budget", price=77, quantity=4),
    product(id=4, name="computer", description="computer budget", price=99, quantity=5),
]
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
def init__db():
    db = Session()
    count = db.query(database_models.product).count()
    if count ==0:
       for product in products:
           db.add(database_models.product(**product.model_dump()))
       db.commit()
init__db()
@app.get("/products")
def get_all_products(db: DBSession = Depends(get_db)):
    db_products = db.query(database_models.product).all()
    return db_products
     
     

@app.get("/product/{id}")
def get_product_by_id(db: DBSession = Depends(get_db)):
    db_products = db.query(database_models.product).filter(database_models.product.id== id).first()
        
    if db_products:
       return db_products
    return "product not found"

@app.post("/product")
def add_product(product: product, db: DBSession = Depends(get_db)):
    db.add(database_models.product(**product.model_dump()))
    db.commit()
    
    return product

@app.put("/product/{id}")
def update_product(id: int, product: product,db: DBSession = Depends(get_db)):
    db_products = db.query(database_models.product).filter(database_models.product.id== id).first()
    if db_products:
        db_products.name = product.name
        db_products.description= product.description
        db_products.price= product.price
        db_products.quantity=product.quantity
        db.commit()    
        return "product updated"
    else:        
        return "no product found"

@app.delete("/product/{id}")
def delete_product(id: int,db: DBSession = Depends(get_db)):
        db_products = db.query(database_models.product).filter(database_models.product.id== id).first()
                
        if db_products:
            db.delete(db_products)
            db.commit()
        else:    
            return "no product found"
