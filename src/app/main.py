from fastapi import FastAPI
from src.app.api.v1 import api_router
from src.app.core.config import settings

# Create FastAPI application instance
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Ecommerce Product Management API",
    version="1.0.0"
)

# Include API router with version prefix
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root():
    """Root endpoint to verify the API is running"""
    return {
        "message": "Ecommerce Product Management API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
