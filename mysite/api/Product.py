from fastapi import HTTPException, Depends, APIRouter
from mysite.database.models import Product
from mysite.database.schema import ProductOutSchema,ProductInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


product_router = APIRouter(prefix="/product", tags=["Product"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_router.post("/", response_model=ProductOutSchema)
async def create_product(product:ProductInputSchema, db:Session = Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db

@product_router.get("/", response_model=List[ProductOutSchema])
async def list_product(db:Session = Depends(get_db)):
    return db.query(Product).all()

@product_router.get("/{product_id}", response_model=ProductOutSchema)
async def detail_category(product_id:int, db:Session = Depends(get_db)):
  product = db.query(Product).filter(Product.id == product_id).first()
  if not product:
      raise HTTPException(detail='Мындай категори жок', status_code=404)

  return product

@product_router.put("/{product_id}", response_model=dict)
async def update_product(product_id:int, product: ProductInputSchema,
                          db:Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
     raise HTTPException(detail='Мындай категори жок', status_code=404)

@product_router.delete("/{category_id}", response_model=dict)
async def delete_category(category_id:int, db:Session = Depends(get_db)):
    category_id = db.query(Product).filter(Product.id == category_id).first()
    if not category_id:
        raise HTTPException(detail='Мындай категори жок', status_code=404)

    db.delete(category_id)
    db.commit()
    return {'message': 'Категори удалит болду'}



