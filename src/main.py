from types import SimpleNamespace

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.gzip import GZipMiddleware

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from src.api.routers import home_router, books_router, recommendation_router
from src.core.middleware import RequestIDMiddleware, SecurityHeadersMiddleware
from src.core.errors import register_exception_handlers

app = FastAPI(
    title="Library API",
    description="Read-only Library endpoints.",
    version="0.1.0",
)

# --- Make type checkers happy about `app.state` ---
app.state: SimpleNamespace  # type: ignore[attr-defined]

# --- Rate limiter (simple defaults) ---
limiter = Limiter(key_func=get_remote_address, default_limits=["60/minute"])
app.state.limiter = limiter  # now no type-checker warning
app.add_middleware(SlowAPIMiddleware)


@app.exception_handler(RateLimitExceeded)
async def _rate_limit_handler(request, _exc):
    from api.schemas.error import Problem

    return JSONResponse(
        status_code=429,
        content=Problem(
            title="Too Many Requests",
            status=429,
            detail="rate_limit_exceeded",
            trace_id=getattr(request.state, "request_id", None),
        ).model_dump(),
    )


# --- Core middlewares ---
app.add_middleware(GZipMiddleware, minimum_size=1024)
app.add_middleware(RequestIDMiddleware)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
    max_age=600,
)

# --- Errors as Problem+JSON ---
register_exception_handlers(app)

# --- Routers under /library ---
app.include_router(home_router, prefix="/library")
app.include_router(books_router, prefix="/library")
app.include_router(recommendation_router, prefix="/library")
