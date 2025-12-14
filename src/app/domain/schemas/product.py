from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class ProductBase(BaseModel):
    sku: str
    name: str
    brand: Optional[str] = None
    sale_price: Decimal

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int
    description: Optional[str] = None
    
    class Config:
        from_attributes = True