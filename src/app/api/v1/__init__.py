from fastapi import APIRouter
from src.app.api.v1.routers import products, categories
from src.app.core.config import settings

api_router = APIRouter()

# Include all routers with their prefixes
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])

