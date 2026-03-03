from fastapi import HTTPException, Depends, APIRouter
from mysite.database.models import Category
from mysite.database.schema import CategoryOutSchema,CategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


category_router = APIRouter(prefix="/category", tags=["Category"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@category_router.post("/", response_model=CategoryOutSchema)
async def create_category(category:CategoryInputSchema, db:Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@category_router.get("/", response_model=List[CategoryOutSchema])
async def list_categories(db:Session = Depends(get_db)):
    return db.query(Category).all()

@category_router.get("/{category_id}", response_model=CategoryOutSchema)
async def detail_category(category_id:int, db:Session = Depends(get_db)):
  category = db.query(Category).filter(Category.id == category_id).first()
  if not category:
      raise HTTPException(detail='Мындай категори жок', status_code=404)

  return category

@category_router.put("/{category_id}", response_model=dict)
async def update_category(category_id:int, category: CategoryInputSchema,
                          db:Session = Depends(get_db)):
   category_id =  db.query(Category).filter(Category.id == category_id).first()
   if not category_id:
    raise HTTPException(detail='Мындай категори жок', status_code=404)

   for category_key , category_values in category.dict().items():
       setattr(category_id, category_key, category_values)

       db.commit()
       db.refresh(category_id)
       return {'message': 'Категори озгорулду'}

@category_router.delete("/{category_id}", response_model=dict)
async def delete_category(category_id:int, db:Session = Depends(get_db)):
    category_id = db.query(Category).filter(Category.id == category_id).first()
    if not category_id:
        raise HTTPException(detail='Мындай категори жок', status_code=404)

    db.delete(category_id)
    db.commit()
    return {'message': 'Категори удалит болду'}



