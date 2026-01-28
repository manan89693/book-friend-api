from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from src.db.base import Base


class MediaType(Base):
    __tablename__ = "media_types"
    __table_args__ = {"schema": "library"}

    id = Column(UUID(as_uuid=True), primary_key=True)
    name = Column(String, nullable=False, unique=True)


class BookMediaType(Base):
    __tablename__ = "book_media_types"
    __table_args__ = {"schema": "library"}

    book_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.books.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    media_type_id = Column(
        UUID(as_uuid=True),
        ForeignKey("library.media_types.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
