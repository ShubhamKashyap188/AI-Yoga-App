"""Main FastAPI application."""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import settings
from app.database.mongo import connect_to_mongo, close_mongo_connection
from app.database.vector_db import initialize_vector_db
from app.database.mongo import get_database
from app.database.vector_db import get_collection
from app.api import auth_routes, yoga_routes, booking_routes, ai_routes, admin_routes

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events."""
    # Startup
    logger.info("Starting Yoga Platform API...")
    try:
        await connect_to_mongo()
        logger.info("MongoDB connected successfully")
    except Exception as e:
        logger.warning(f"MongoDB connection failed (continuing without DB): {e}")
    
    try:
        await initialize_vector_db()
        logger.info("Vector DB initialized successfully")
    except Exception as e:
        logger.warning(f"Vector DB initialization failed (continuing): {e}")

    yield

    # Shutdown
    logger.info("Shutting down Yoga Platform API...")
    await close_mongo_connection()
    logger.info("Database connections closed")


# Create FastAPI app
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(auth_routes.router)
app.include_router(yoga_routes.router)
app.include_router(booking_routes.router)
app.include_router(ai_routes.router)
app.include_router(admin_routes.router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to AI Yoga Platform",
        "version": settings.API_VERSION,
        "docs": "/docs",
        "openapi": "/openapi.json",
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "AI Yoga Platform API",
    }


@app.get("/health/dependencies")
async def health_dependencies():
    """Dependency checks for troubleshooting local setup."""
    mongo_ok = False
    vector_ok = False
    mongo_error = None
    vector_error = None

    try:
        db = get_database()
        mongo_ok = db is not None
    except Exception as exc:
        mongo_error = str(exc)

    try:
        _ = get_collection()
        vector_ok = True
    except Exception as exc:
        vector_error = str(exc)

    return {
        "api": "ok",
        "mongo": {"ok": mongo_ok, "error": mongo_error},
        "vector_db": {"ok": vector_ok, "error": vector_error},
    }


@app.get("/api/status")
async def api_status():
    """Get API status."""
    return {
        "status": "operational",
        "version": settings.API_VERSION,
        "environment": "production" if not settings.DEBUG else "development",
    }


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level="info",
    )
