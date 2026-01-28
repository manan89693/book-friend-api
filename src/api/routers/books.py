from uuid import UUID
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query, status, Response
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from src.db.session import get_db
from src.db.models.book import Book
from src.api.schemas.book import BookCard, BookOut

router = APIRouter(prefix="/books", tags=["books"])

# Allowlist of sortable fields
ALLOWED_SORT_FIELDS = {
    "title": Book.title,
    "author": Book.author,
    "year": Book.year,
    "rating": Book.rating,
}


def build_order_by(sort_param: str) -> List:
    if not sort_param:
        return [Book.title.asc(), Book.id.asc()]

    order_by = []
    for raw in sort_param.split(","):
        raw = raw.strip()
        if not raw:
            continue
        desc = raw.startswith("-")
        key = raw[1:] if desc else raw
        col = ALLOWED_SORT_FIELDS.get(key)
        if col is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid sort field '{key}'. Allowed: {', '.join(sorted(ALLOWED_SORT_FIELDS.keys()))}",
            )
        order_by.append(col.desc() if desc else col.asc())

    # Deterministic pagination
    order_by.append(Book.id.asc())
    return order_by


@router.get("/", response_model=list[BookCard], status_code=status.HTTP_200_OK)
def list_books(
    response: Response,
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0, le=100_000),
    q: Optional[str] = Query(
        None, min_length=1, max_length=100, description="Search in title or author"
    ),
    min_rating: Optional[float] = Query(None, ge=0, le=5),
    sort: str = Query(
        "title", description="Comma-separated. '-' for desc. e.g., -rating,year"
    ),
    db: Session = Depends(get_db),
):
    # Base + filters
    stmt = select(Book)
    if q:
        ilike = f"%{q}%"
        stmt = stmt.where((Book.title.ilike(ilike)) | (Book.author.ilike(ilike)))
    if min_rating is not None:
        stmt = stmt.where(Book.rating >= min_rating)

    # Sorting
    stmt = stmt.order_by(*build_order_by(sort))

    # Total for current filter
    total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()

    # Page
    items = db.execute(stmt.limit(limit).offset(offset)).scalars().all()

    # Headers
    response.headers["X-Total-Count"] = str(total)
    response.headers.setdefault("Cache-Control", "public, max-age=60")

    return items


@router.get("/{book_id}", status_code=status.HTTP_200_OK, response_model=BookOut)
def get_book_details(book_id: UUID, response: Response, db: Session = Depends(get_db)):
    book = db.get(Book, book_id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )
    response.headers.setdefault("Cache-Control", "public, max-age=300")
    return book
