from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from service.core.config import settings
from service.core.logger import LoggerManager
from service.api.routes import router
from service.api.errors import global_exception_handler, validation_exception_handler
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    LoggerManager.setup(
        log_dir=settings.LOG_DIR,
        level=settings.LOG_LEVEL,
        rotation=settings.LOG_ROTATION,
        retention=settings.LOG_RETENTION
    )
    yield
    # Shutdown
    pass

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(router, prefix="/api/v1")

app.add_exception_handler(Exception, global_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
