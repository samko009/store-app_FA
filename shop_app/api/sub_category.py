from fastapi import APIRouter, Depends, HTTPException
from shop_app.database.models import SubCategory
from shop_app.database.schema import SubCategoryOutSchema, SubCategoryInputSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix='/sub_category', tags=['Sub_Category'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subcategory_router.post('/', response_model=SubCategoryOutSchema)
async def sub_category(sub_category: SubCategoryInputSchema, db: Session = Depends(get_db)):
    sub_category_db = SubCategory(**sub_category.dict())
    db.add(sub_category_db)
    db.commit()
    db.refresh(sub_category_db)
    return sub_category_db

@subcategory_router.get('/', response_model=List[SubCategoryOutSchema])
async def list_subcategory(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()

@subcategory_router.get('/{sub_category_id}/', response_model=SubCategoryOutSchema)
async def detail_subcategory(sub_category_id: int, db: Session = Depends(get_db)):
    sub_category = db.query(SubCategory).filter(SubCategory.id==sub_category_id).first()
    if not sub_category:
        raise HTTPException(status_code=400, detail='Эй мындай категори жооок!!')
    return sub_category

@subcategory_router.put('/{sub_category_id}/', response_model=dict)
async def update_subcategory(sub_category_id: int, category: SubCategoryInputSchema,
                            db: Session = Depends(get_db)):
    sub_category_db = db.query(SubCategory).filter(SubCategory.id==sub_category_id).first()
    if not sub_category_db:
        raise  HTTPException(detail='Мындай категори жок', status_code=400)

    for sub_category_key, sub_category_value in sub_category.dict().items():
        setattr(sub_category_db, sub_category_key, sub_category_value)

        db.commit()
        db.refresh(sub_category_db)
        return {'message': 'Категория озгорулду'}


@subcategory_router.delete('/{sub_category_id}/', response_model=dict)
async def delete_subcategory(category_id: int, db: Session = Depends(get_db)):
    sub_category_db = db.query(SubCategory).filter(SubCategory.id == sub_category).first()
    if not sub_category_db:
        raise  HTTPException(detail='Мындай категори жок', status_code=400)

    db.delete(sub_category_db)
    db.commit()
    return {'message': 'Категори удалить болду'}