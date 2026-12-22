"""Expose deployment metadata and health probes for CI/CD smoke tests."""
from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse

from app.config import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    metadata = settings if settings is not None else Settings.from_env()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        application.state.ready = True
        try:
            yield
        finally:
            application.state.ready = False

    application = FastAPI(
        title="Build Metadata API",
        version=metadata.version,
        lifespan=lifespan,
    )
    application.state.ready = False

    @application.get("/healthz")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @application.get("/readyz")
    def readiness(request: Request) -> JSONResponse:
        ready = request.app.state.ready
        return JSONResponse(
            status_code=200 if ready else 503,
            content={"status": "ready" if ready else "not_ready"},
        )

    @application.get("/api/v1/build")
    def build(response: Response) -> dict[str, str]:
        response.headers["Cache-Control"] = "no-store"
        return {
            "version": metadata.version,
            "commit": metadata.commit,
            "environment": metadata.environment,
        }

    return application


app = create_app()
