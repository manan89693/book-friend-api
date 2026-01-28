from sqlalchemy import Column, String, Integer, Text, Numeric, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from src.db.base import Base


class Book(Base):
    __tablename__ = "books"
    __table_args__ = (
        CheckConstraint("rating BETWEEN 0 AND 5", name="books_rating_between_0_5"),
        CheckConstraint(
            "featured_rating BETWEEN 0 AND 5", name="books_featured_rating_between_0_5"
        ),
        CheckConstraint(
            "sentiment_score BETWEEN 0 AND 5", name="books_sentiment_score_between_0_5"
        ),
        {"schema": "library"},
    )

    id = Column(UUID(as_uuid=True), primary_key=True)
    title = Column(String, nullable=False)
    author = Column(String)
    year = Column("year", Integer)  # quoted identifier in SQL -> explicit name
    description = Column(Text)
    image_url = Column(Text)
    reviews_count = Column(Integer)
    rating = Column(Numeric(3, 2))
    featured_rating = Column(Numeric(3, 2))
    sentiment_score = Column(Numeric(3, 2))
    summary = Column(Text)
