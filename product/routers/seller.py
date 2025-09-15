from typing import List
from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import status, Response, HTTPException
from fastapi.params import Depends
from passlib.context import CryptContext
from product import models, schemas

router = APIRouter()
from ..database import get_db

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post('/seller', tags=['Seller'])
def create_seller(request: schemas.Seller, db: Session = Depends(get_db)):
    hashed_password = pwd_context.hash(request.password)
    new_seller = models.Seller(
        username=request.username,email=request.email,password=hashed_password)
    
    db.add(new_seller)
    db.commit()
    db.refresh(new_seller)
    return new_seller 