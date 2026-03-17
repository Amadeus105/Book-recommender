import pickle, pandas as pd
import numpy as np
from sqlalchemy.orm import Session
from models import Book

MATRIX_PATH = '../data/similarity_matrix.pkl'

_sim_matrix = None

def get_similarity_matrix():
    global _sim_matrix
    if _sim_matrix is None:
        with open(MATRIX_PATH, 'rb') as f:
            _sim_matrix = pickle.load(f)
    return _sim_matrix

def get_recommendations(book_id: int, db: Session, n: int = 6):
    sim = get_similarity_matrix()
    all_books = db.query(Book).all()
    book_ids  = [b.id for b in all_books]

    if book_id not in book_ids:
        return []

    idx = book_ids.index(book_id)
    scores = list(enumerate(sim[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = [s for s in scores if book_ids[s[0]] != book_id]

    top_ids = [book_ids[s[0]] for s in scores[:n]]
    return db.query(Book).filter(Book.id.in_(top_ids)).all()
