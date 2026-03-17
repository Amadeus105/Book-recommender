import pandas as pd
import numpy as np
import pickle, os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from database import engine, SessionLocal
from models import Base, Book

CSV_PATH  = '../data/books.csv'
MATRIX_PATH = '../data/similarity_matrix.pkl'

def clean_data(df):
    df.columns = df.columns.str.strip()  # remove leading/trailing spaces
    df = df.drop_duplicates(subset=['isbn13'])
    df['description']  = df['description'].fillna('')
    df['categories']   = df['categories'].fillna('Unknown')
    df['authors']      = df['authors'].fillna('Unknown')
    df['average_rating'] = pd.to_numeric(df['average_rating'], errors='coerce').fillna(0)
    df['num_pages']    = pd.to_numeric(df['num_pages'], errors='coerce').fillna(0).astype(int)
    df['ratings_count'] = pd.to_numeric(df['ratings_count'], errors='coerce').fillna(0).astype(int)
    df['published_year'] = pd.to_numeric(df['published_year'], errors='coerce').fillna(0).astype(int)
    # Combine fields for TF-IDF
    df['soup'] = (df['title'] + ' ' + df['authors'] + ' ' +
                  df['categories'] + ' ' + df['description'])
    return df.reset_index(drop=True)

def load_to_db(df):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    db.query(Book).delete()
    for _, row in df.iterrows():
        book = Book(
            isbn13        = str(row.get('isbn13', '')),
            title         = row['title'],
            authors       = row['authors'],
            categories    = row['categories'],
            description   = row['description'],
            thumbnail     = row.get('thumbnail', ''),
            published_year= int(row['published_year']),
            average_rating= float(row['average_rating']),
            num_pages     = int(row['num_pages']),
            ratings_count = int(row['ratings_count']),
        )
        db.add(book)
    db.commit()
    db.close()
    print(f'Loaded {len(df)} books into the database.')

def build_similarity_matrix(df):
    tfidf = TfidfVectorizer(stop_words='english', max_features=10000)
    tfidf_matrix = tfidf.fit_transform(df['soup'])
    sim_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)
    with open(MATRIX_PATH, 'wb') as f:
        pickle.dump(sim_matrix, f)
    print(f'Similarity matrix saved: {sim_matrix.shape}')
    return sim_matrix


if __name__ == '__main__':
    print('Reading CSV...')
    df = pd.read_csv(CSV_PATH)
    print(f'Raw rows: {len(df)}')
    df = clean_data(df)
    print(f'Clean rows: {len(df)}')
    load_to_db(df)
    build_similarity_matrix(df)
    print('Done!')
