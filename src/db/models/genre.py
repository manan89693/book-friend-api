from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from src.db.base import Base


class Genre(Base):
    __tablename__ = "genres"
    __table_args__ = {"schema": "library"}

    id = Column(UUID(as_uuid=True), primary_key=True)
    name = Column(String, nullable=False, unique=True)


class BookGenre(Base):
    __tablename__ = "book_genres"
    __table_args__ = {"schema": "library"}

    book_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.books.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    genre_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.genres.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
