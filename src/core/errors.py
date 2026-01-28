import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from src.api.schemas.error import Problem

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        trace_id = getattr(request.state, "request_id", None)
        problem = Problem(
            title=exc.detail or exc.__class__.__name__,
            status=exc.status_code,
            trace_id=trace_id,
        )
        return JSONResponse(status_code=exc.status_code, content=problem.model_dump())

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ):
        trace_id = getattr(request.state, "request_id", None)
        detail = exc.errors()
        problem = Problem(
            title="Validation Error", status=422, detail=str(detail), trace_id=trace_id
        )
        return JSONResponse(status_code=422, content=problem.model_dump())

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        trace_id = getattr(request.state, "request_id", None)
        logger.exception("Unhandled error", extra={"trace_id": trace_id})
        problem = Problem(
            title="Internal Server Error",
            status=500,
            detail="unexpected_error",
            trace_id=trace_id,
        )
        return JSONResponse(status_code=500, content=problem.model_dump())
