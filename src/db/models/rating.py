from sqlalchemy import Column, SmallInteger, ForeignKey, CheckConstraint, Index
from sqlalchemy.dialects.postgresql import UUID
from src.db.base import Base


class Rating(Base):
    __tablename__ = "rating"  # singular per SQL
    __table_args__ = (
        CheckConstraint("rating BETWEEN 0 AND 5", name="rating_between_0_5"),
        Index("idx_rating_user", "user_id"),
        Index("idx_rating_book", "book_id"),
        {"schema": "library"},
    )

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.users.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    book_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.books.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    rating = Column(SmallInteger, nullable=False)
