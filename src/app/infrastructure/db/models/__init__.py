# Import all models so Alembic can discover them for migrations
from src.app.infrastructure.db.models.category import Category, CategoryAttribute, AttributeDataType
from src.app.infrastructure.db.models.product import Product, ProductAttribute

__all__ = [
    "Category",
    "CategoryAttribute", 
    "AttributeDataType",
    "Product",
    "ProductAttribute"
]

