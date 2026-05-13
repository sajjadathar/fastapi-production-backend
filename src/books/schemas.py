from pydantic import BaseModel
from datetime import datetime, date
import uuid
from typing import List

from src.tags.schemas import TagModel
from src.reviews.schemas import ReviewModel

class Book(BaseModel):
    uid: uuid.UUID
    title:str
    author:str
    publisher:str
    published_date: date
    page_count:int
    language:str
    created_at: datetime
    updated_at: datetime


class BookDetailModel(Book):
    reviews: List[ReviewModel]
    tags:List[TagModel]

class BookCreateModel(BaseModel):
    title:str
    author:str
    publisher:str
    published_date: str
    page_count:int
    language:str


class BookUpdateModel(BaseModel):
    title:str
    author:str
    publisher:str
    page_count:int
    language:str


# class BookCreateModel(BaseModel):
#     """
#         This class is used to validate the request when creating or updating a book
#     """
#     title: str
#     author: str
#     isbn: str
#     description: str

# "id": 1,
# "title": "Think Python",
# "author": "Allen B. Downey",
# "publisher": "O'Reilly Media",
# "published_date": "2021-01-01",
# "page_count": 1234,
# "language": "English",