from typing import List
from fastapi import FastAPI, status, Response, HTTPException
from fastapi.params import Depends
from sqlalchemy.orm import Session
from .import schemas
from .import models
from .database import engine, SessionLocal
from passlib.context import CryptContext
from .database import get_db
from .routers import product, seller, login

app = FastAPI(
    title="Product API",
    description="API for product",
    terms_of_service="http://www.google.com",
    contact={
        "name": "Quan",
        "url": "https://www.facebook.com/quanchip00/",
        "email": "youremail@example.com"  # optional
    },
    # docs_url="/documentation"
)

app.include_router(product.router)
app.include_router(seller.router)
app.include_router(login.router)



models.Base.metadata.create_all(engine)




