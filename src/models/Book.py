from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class BookRequest(BaseModel):
    id: Optional[int] = Field(description="Book ID - not required on create", default=None)
    title: str = Field(min_length=3, max_length=50)
    author: str = Field(min_length=3, max_length=50)
    description: str = Field(min_length=3, max_length=150)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(default=2026)

    class Config:
        schema_extra = {
            "example": {
                "title": "New Book",
                "author": "New Author",
                "description": "New Description",
                "rating": 0,
                "published_date": 2026
            }
        }


class Book:
    def __init__(self, id: int, title: str, author: str, description: str, rating: int, published_date: int):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date