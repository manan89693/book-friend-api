from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from src.db.base import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "library"}

    id = Column(UUID(as_uuid=True), primary_key=True)
    username = Column(String, nullable=False, unique=True)
