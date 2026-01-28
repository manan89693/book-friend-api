from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.core.config import config

# 5s statement timeout for psycopg2
connect_args = {"options": "-c statement_timeout=5000"}

engine = create_engine(
    config.DATABASE_URL, pool_pre_ping=True, connect_args=connect_args
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
