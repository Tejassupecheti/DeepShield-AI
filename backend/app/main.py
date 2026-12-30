import json
import logging
from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from backend.app.api.routes import router
from backend.app.core.config import load_settings
from backend.app.schemas.status import Error

logger = logging.getLogger("deepshield")
logger.addHandler(logging.StreamHandler())
logger.propagate = False
logger.setLevel(logging.INFO)


def failure(status: int, headers=None):
    message = HTTPStatus(status).phrase if status in HTTPStatus else "Request failed"
    return JSONResponse(
        Error(error=message).model_dump(), status_code=status, headers=headers
    )


def create_app() -> FastAPI:
    settings = load_settings()
    minimum_level = logging.getLevelNamesMapping()[settings.log_level]
    app = FastAPI(title="DeepShield AI", openapi_url=None)
    app.include_router(router)

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        return failure(exc.status_code, exc.headers)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, exc: RequestValidationError):
        return failure(422)

    @app.middleware("http")
    async def log_status(request: Request, call_next):
        try:
            response = await call_next(request)
        except Exception:  # noqa: BLE001 - prevent raw exceptions reaching server logs
            response = failure(500)
        status = response.status_code
        level = (
            logging.ERROR
            if status >= 500
            else logging.WARNING
            if status >= 400
            else logging.INFO
        )
        if level >= minimum_level:
            logger.log(level, json.dumps({"event": "request", "status": status}))
        return response

    return app
