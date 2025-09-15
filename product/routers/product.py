from typing import List
from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import status, Response, HTTPException
from fastapi.params import Depends
from passlib.context import CryptContext
from product import models, schemas
from product.routers.login import get_current_user

router = APIRouter()
from ..database import get_db


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post('/product', status_code=status.HTTP_201_CREATED, tags=['Products'])
def add(request: schemas.Product, db: Session = Depends(get_db)):
    new_product = models.Product(
        name=request.name,description=request.description,price=request.price,
            seller_id=1)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return request

@router.get('/', response_model=List[schemas.DisplayProduct])
def getProducts(db: Session = Depends(get_db), current_user:schemas.Seller = Depends(get_current_user)):
    products = db.query(models.Product).all()
    return products

@router.get('/products', response_model=List[schemas.DisplayProduct], tags=['Products'])
def getProducts(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    return products


@router.get('/product/{id}', response_model=schemas.DisplayProduct, tags=['Products'])
def getProduct(id, response: Response, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail='Product not found')
    return product


@router.delete('/product/{id}', tags=['Products'])
def getProduct(id, db: Session = Depends(get_db)):
    db.query(models.Product).filter(models.Product.id == id).delete(synchronize_session=False)
    db.commit()
    return {'Deleted a product'}


@router.put('/product/{id}', tags=['Products'])
def update(id, request: schemas.Product, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id)
    if not product.first():
        return {"Product not found"}
    product.update(request.dict())
    db.commit()
    return {'Product updated'}