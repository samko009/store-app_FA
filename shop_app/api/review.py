from alembic.autogenerate import Rewriter
from fastapi import APIRouter, Depends, HTTPException
from shop_app.database.models import Review
from shop_app.database.schema import ReviewOutSchema, ReviewInputSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

review_router = APIRouter(prefix='/review', tags=['Review'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post('/', response_model=ReviewOutSchema)
async def reviews(review: ReviewInputSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.get('/', response_model=List[ReviewOutSchema])
async def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()

@review_router.get('/{review_id}/', response_model=ReviewOutSchema)
async def detail_reviews(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id==review_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='Эй мындай категори жооок!!')
    return review

@review_router.put('/{review_id}/', response_model=dict)
async def update_reviews(review_id: int, product: ReviewInputSchema,
                            db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id==review_id).first()
    if not review_db:
        raise  HTTPException(detail='Мындай категори жок', status_code=400)

    for product_key, product_value in product.dict().items():
        setattr(review_db, product_key, product_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Категория озгорулду'}


@review_router.delete('/{review_id}/', response_model=dict)
async def delete_reviews(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise  HTTPException(detail='Мындай категори жок', status_code=400)

    db.delete(review_db)
    db.commit()
    return {'message': 'Категори удалить болду'}