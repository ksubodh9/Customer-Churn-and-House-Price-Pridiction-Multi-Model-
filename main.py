# main.py

from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import SQLModel, create_engine
from routes import items
from db import engine
from routes import predict_house

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}


app.include_router(items.router, prefix="/items")
app.include_router(predict_house.router, prefix="/ml", tags=["HousePricePredictor"])