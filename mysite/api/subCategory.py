from fastapi import HTTPException, Depends, APIRouter
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryOutSchema,SubCategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subCategory_router = APIRouter(prefix="/ subCategory", tags=[" SubCategory"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subCategory_router.post("/", response_model=SubCategoryOutSchema)
async def create_category(subcategory:SubCategoryInputSchema, db:Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db

@subCategory_router.get("/", response_model=List[SubCategoryOutSchema])
async def list_categories(db:Session = Depends(get_db)):
    return db.query(SubCategory).all()

@subCategory_router.get("/{subcategory_id}", response_model=SubCategoryOutSchema)
async def detail_category(subcategory_id:int, db:Session = Depends(get_db)):
  subcategory = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
  if not subcategory:
      raise HTTPException(detail='Мындай категори жок', status_code=404)

  return subcategory

@subCategory_router.put("/{category_id}", response_model=dict)
async def update_category(subcategory_id:int, subcategory: SubCategoryInputSchema,
                          db:Session = Depends(get_db)):
   subcategory_id =  db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
   if not subcategory_id:
    raise HTTPException(detail='Мындай категори жок', status_code=404)

   for subcategory_key , subcategory_values in subcategory.dict().items():
       setattr(subcategory_id, subcategory_key, subcategory_values)

       db.commit()
       db.refresh(subcategory_id)
       return {'message': 'Категори озгорулду'}

@subCategory_router.delete("/{subcategory_id}", response_model=dict)
async def delete_category(subcategory_id:int, db:Session = Depends(get_db)):
    subcategory_id = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_id:
        raise HTTPException(detail='Мындай категори жок', status_code=404)

    db.delete(subcategory_id)
    db.commit()
    return {'message': 'Категори удалит болду'}



