from uuid import UUID
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BookOut(BaseModel):
    id: UUID
    title: str
    author: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    reviews_count: Optional[int] = None
    rating: Optional[float] = None
    featured_rating: Optional[float] = None
    sentiment_score: Optional[float] = None
    summary: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class BookBrief(BaseModel):
    id: UUID
    title: str
    author: Optional[str] = None
    image_url: Optional[str] = None
    rating: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)


class BookCard(BaseModel):
    id: UUID
    title: str
    author: Optional[str] = None
    image_url: Optional[str] = None
    rating: Optional[float] = None
    year: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)
