from .home import router as home_router
from .books import router as books_router
from .recommendation import router as recommendation_router

__all__ = ["home_router", "books_router", "recommendation_router"]
