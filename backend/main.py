from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from database import get_db
from models import Book
from recommender import get_recommendations
from llm import recommend_via_llm

app = FastAPI(title='Book Recommender API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

class BookOut(BaseModel):
    id: int
    title: str
    authors: str
    categories: str
    description: str
    thumbnail: str
    published_year: int
    average_rating: float
    num_pages: int
    ratings_count: int
    class Config: from_attributes = True

class LLMRequest(BaseModel):
    query: str
    n: int = 5

@app.get('/books', response_model=List[BookOut])
def list_books(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return db.query(Book).offset(skip).limit(limit).all()

@app.get('/books/search', response_model=List[BookOut])
def search_books(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    like = f'%{q}%'
    return db.query(Book).filter(
        Book.title.ilike(like) |
        Book.authors.ilike(like) |
        Book.categories.ilike(like)
    ).limit(30).all()

@app.get('/books/{book_id}', response_model=BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail='Book not found')
    return book

@app.get('/recommend/{book_id}', response_model=List[BookOut])
def recommend(book_id: int, n: int = 6, db: Session = Depends(get_db)):
    return get_recommendations(book_id, db, n)

@app.post('/recommend/llm', response_model=List[BookOut])
def recommend_llm(req: LLMRequest, db: Session = Depends(get_db)):
    return recommend_via_llm(req.query, db, req.n)
