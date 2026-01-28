from sqlalchemy import (
    Column,
    SmallInteger,
    ForeignKey,
    Float,
    Text,
    CheckConstraint,
    Index,
)
from sqlalchemy.dialects.postgresql import UUID, TIMESTAMP
from sqlalchemy.sql import func
from src.db.base import Base


class BookRec(Base):
    __tablename__ = "book_recs"
    __table_args__ = (
        CheckConstraint("rank BETWEEN 1 AND 5", name="book_recs_rank_between_1_5"),
        Index("idx_book_recs_base_rank", "base_book_id", "rank"),
        {"schema": "library"},
    )

    base_book_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.books.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    rec_book_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.books.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    rank = Column(SmallInteger, nullable=False)
    score = Column(Float, nullable=False)
    reason = Column(Text)
    updated_at = Column(
        TIMESTAMP(timezone=True), nullable=False, server_default=func.now()
    )
