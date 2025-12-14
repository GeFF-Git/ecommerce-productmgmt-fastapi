from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# --- Attribute Schemas ---
class CategoryAttributeBase(BaseModel):
    name: str
    display_name: str
    data_type_id: int

class CategoryAttributeCreate(CategoryAttributeBase):
    pass

class CategoryAttributeResponse(CategoryAttributeBase):
    id: int
    category_id: int
    is_active: bool

    class Config:
        from_attributes = True

# --- Category Schemas ---
class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryCreate(CategoryBase):
    attributes: Optional[List[CategoryAttributeCreate]] = []

class CategoryResponse(CategoryBase):
    id: int
    is_active: bool
    created_date: datetime
    attributes: List[CategoryAttributeResponse] = []

    class Config:
        from_attributes = True