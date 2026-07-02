from fastapi import FastAPI

from logos_api.config import get_settings
from logos_api.interfaces.http.routes.health import router as health_router


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="Logos AI API",
        version="0.1.0",
        debug=settings.debug,
    )
    app.include_router(health_router)
    return app


app = create_app()
