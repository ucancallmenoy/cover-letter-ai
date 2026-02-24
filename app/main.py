"""Cover Letter AI — FastAPI application entry point."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.core.exceptions import AppBaseException
from app.core.logging_config import setup_logging
from app.core.settings import get_settings

settings = get_settings()

# ── Logging ──────────────────────────────────────────────────────────────────
setup_logging(level=settings.log_level)
logger = logging.getLogger(__name__)

# ── Application ──────────────────────────────────────────────────────────────
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── Routes ───────────────────────────────────────────────────────────────────
app.include_router(router)


# ── Global Exception Handlers ────────────────────────────────────────────────
@app.exception_handler(AppBaseException)
async def app_exception_handler(request: Request, exc: AppBaseException) -> JSONResponse:
    """Handle all application-specific exceptions and return a safe payload."""
    logger.warning("AppBaseException: %s (status=%d)", exc.message, exc.status_code)
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Catch-all for unexpected errors — never leak internals to clients."""
    logger.exception("Unhandled exception: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred."},
    )


# ── Startup ──────────────────────────────────────────────────────────────────
@app.on_event("startup")
async def on_startup() -> None:
    """Log application startup."""
    logger.info("%s v%s started.", settings.app_name, settings.app_version)