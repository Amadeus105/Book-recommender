from sqlalchemy import Column, Integer, String, Float, Text
from database import Base

class Book(Base):
    __tablename__ = 'books'

    id              = Column(Integer, primary_key=True, index=True)
    isbn13          = Column(String, unique=True, index=True)
    title           = Column(String, index=True)
    authors         = Column(String)
    categories      = Column(String)
    description     = Column(Text)
    thumbnail       = Column(String)
    published_year  = Column(Integer)
    average_rating  = Column(Float)
    num_pages       = Column(Integer)
    ratings_count   = Column(Integer)
