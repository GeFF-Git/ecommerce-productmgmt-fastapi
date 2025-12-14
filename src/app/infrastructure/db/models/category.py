from typing import List, Optional, TYPE_CHECKING
from datetime import datetime
from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from src.app.infrastructure.db.base import Base

if TYPE_CHECKING:
    from .product import Product

class AttributeDataType(Base):
    __tablename__ = "attribute_data_types"

    id: Mapped[int] = mapped_column("DataTypeID", Integer, primary_key=True)
    name: Mapped[str] = mapped_column("DataTypeName", String(50))
    is_active: Mapped[bool] = mapped_column("IsActive", Boolean, default=True)

class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column("CategoryID", Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column("CategoryName", String(100), unique=True)
    description: Mapped[Optional[str]] = mapped_column("CategoryDescription", String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column("IsActive", Boolean, default=True)
    created_date: Mapped[datetime] = mapped_column("CreatedDate", DateTime, server_default=func.now())
    modified_date: Mapped[Optional[datetime]] = mapped_column("ModifiedDate", DateTime, onupdate=func.now(), nullable=True)

    # Relationships
    attributes: Mapped[List["CategoryAttribute"]] = relationship(back_populates="category", lazy="selectin")
    products: Mapped[List["Product"]] = relationship(back_populates="category")

class CategoryAttribute(Base):
    __tablename__ = "category_attributes"

    id: Mapped[int] = mapped_column("AttributeID", Integer, primary_key=True)
    category_id: Mapped[int] = mapped_column("CategoryID", ForeignKey("categories.CategoryID"))
    name: Mapped[str] = mapped_column("AttributeName", String(100))
    display_name: Mapped[str] = mapped_column("AttributeDisplayName", String(100))
    data_type_id: Mapped[int] = mapped_column("DataTypeID", ForeignKey("attribute_data_types.DataTypeID"))
    is_active: Mapped[bool] = mapped_column("IsActive", Boolean, default=True)

    # Relationships
    category: Mapped["Category"] = relationship(back_populates="attributes")
    data_type: Mapped["AttributeDataType"] = relationship()