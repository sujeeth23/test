from fastapi import FastAPI, Query
from sqlalchemy.orm import Session
from database import *
from model import *
app = FastAPI(title="Recipe Data API")
def get_Test_DB():
    database = Session()
    try:
        return database
    finally:
        database.close()

@app.get("/api/recipes")
def get_recipes_data(page: int = 1,limit: int = 10):
    database = get_Test_DB()
    offset = (page - 1) * limit
    total = database.query(Recipe_data).count()
    recipes = (
        database.query(Recipe_data)
        .order_by(Recipe_data.rating.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {
        "page_data": page,
        "limit_data": limit,
        "total_data": total,
        "data_data": recipes
    }

@app.get("/api/recipes/search")
def search_recipes(
    title: str = None,
    cuisine: str = None,
    total_time: int = None,
    rating: float = None
):
    database = get_Test_DB()
    query = database.query(Recipe_data)

    if title:
        query = query.filter(Recipe_data.title.ilike(f"%{title}%"))
    if cuisine:
        query = query.filter(Recipe_data.cuisine == cuisine)
    if total_time:
        query = query.filter(Recipe_data.total_time <= total_time)
    if rating:
        query = query.filter(Recipe_data.rating >= rating)

    return {"data": query.all()}
