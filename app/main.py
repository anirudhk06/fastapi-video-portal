from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes.v1 import auth as auth_router_v1
from api.routes.v1 import user as user_router_v1
from api.routes.v1 import upload as upload_router_v1

from core.config import settings


def get_app() -> FastAPI:
    app = FastAPI(title="FastAPI Video Portal", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=settings.ALLOWED_CREDENTIALS,
        allow_methods=settings.ALLOWED_METHODS,
        allow_headers=settings.ALLOWED_HEADERS,
    )

    app.include_router(auth_router_v1.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(user_router_v1.router, prefix="/api/v1/users", tags=["users"])
    app.include_router(
        upload_router_v1.router, prefix="/api/v1/upload", tags=["upload"]
    )

    return app


app = get_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG
    )
