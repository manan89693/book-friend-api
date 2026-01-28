from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, join
from src.db.session import get_db
from src.db.models.book_rec import BookRec
from src.db.models.book import Book
from src.api.schemas.rec import BookRecItem, BookBrief

router = APIRouter(prefix="/recommendation", tags=["recommendation"])


@router.get(
    "/{book_id}", response_model=list[BookRecItem], status_code=status.HTTP_200_OK
)
def get_recommendations(book_id: UUID, db: Session = Depends(get_db)):
    j = join(BookRec, Book, BookRec.rec_book_id == Book.id)
    rows = db.execute(
        select(
            BookRec.base_book_id,
            BookRec.rank,
            BookRec.score,
            BookRec.reason,
            Book.id,
            Book.title,
            Book.author,
            Book.image_url,
            Book.rating,
        )
        .select_from(j)
        .where(BookRec.base_book_id == book_id)
        .order_by(BookRec.rank.asc())
    ).all()
    if not rows:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No recommendations found"
        )
    return [
        BookRecItem(
            base_book_id=r[0],
            rank=r[1],
            score=r[2],
            reason=r[3],
            rec_book=BookBrief(
                id=r[4],
                title=r[5],
                author=r[6],
                image_url=r[7],
                rating=float(r[8]) if r[8] is not None else None,
            ),
        )
        for r in rows
    ]
