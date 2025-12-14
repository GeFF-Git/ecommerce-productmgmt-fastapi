from typing import List, Optional, TYPE_CHECKING
from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey
from sqlalchemy.types import Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from src.app.infrastructure.db.base import Base

if TYPE_CHECKING:
    from .category import Category, CategoryAttribute

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column("ProductID", Integer, primary_key=True, index=True)
    category_id: Mapped[int] = mapped_column("CategoryID", ForeignKey("categories.CategoryID"))
    sku: Mapped[str] = mapped_column("ProductSKU", String(50), unique=True)
    name: Mapped[str] = mapped_column("ProductName", String(200))
    description: Mapped[Optional[str]] = mapped_column("ProductDescription", String(2000), nullable=True)
    brand: Mapped[Optional[str]] = mapped_column("Brand", String(100), nullable=True)
    sale_price: Mapped[Decimal] = mapped_column("SalePrice", Numeric(18, 4))
    stock_quantity: Mapped[int] = mapped_column("StockQuantity", Integer, default=0)
    is_active: Mapped[bool] = mapped_column("IsActive", Boolean, default=True)
    created_date: Mapped[datetime] = mapped_column("CreatedDate", DateTime, server_default=func.now())
    modified_date: Mapped[Optional[datetime]] = mapped_column("ModifiedDate", DateTime, onupdate=func.now(), nullable=True)

    # Relationships
    category: Mapped["Category"] = relationship("Category", back_populates="products")
    attributes: Mapped[List["ProductAttribute"]] = relationship(back_populates="product", cascade="all, delete-orphan", lazy="selectin")

class ProductAttribute(Base):
    __tablename__ = "product_attributes"

    id: Mapped[int] = mapped_column("ProductAttributeID", Integer, primary_key=True)
    product_id: Mapped[int] = mapped_column("ProductID", ForeignKey("products.ProductID"))
    attribute_id: Mapped[int] = mapped_column("AttributeID", ForeignKey("category_attributes.AttributeID"))
    value: Mapped[Optional[str]] = mapped_column("AttributeValue", String(200))
    
    product: Mapped["Product"] = relationship(back_populates="attributes")
    attribute_def: Mapped["CategoryAttribute"] = relationship("CategoryAttribute")