from uuid import UUID
from typing import Optional
from pydantic import BaseModel

from .book import BookBrief


class BookRecItem(BaseModel):
    base_book_id: UUID
    rec_book: BookBrief
    rank: int
    score: float
    reason: Optional[str] = None
