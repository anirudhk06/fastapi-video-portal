from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


async def http_exception_handler(request: Request, exc: RequestValidationError):
    errors: dict = {}

    for error in exc.errors():
        field = error["loc"][-1]
        errors.setdefault(field, []).append(error["msg"])

    return JSONResponse(
        status_code=422,
        content={
            "detail": "Validation Error",
            "errors": errors,
        },
    )


def register_exceptions(app: FastAPI):
    app.add_exception_handler(RequestValidationError, http_exception_handler)
