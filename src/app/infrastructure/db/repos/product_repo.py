from sqlalchemy import select
from src.app.infrastructure.db.models.product import Product
from src.app.domain.interfaces.repositories import IProductRepository

class ProductRepository(IProductRepository[Product]):
    def __init__(self, session):
        self.session = session

    async def get_by_id(self, id: int):
        return await self.session.get(Product, id)

    async def add(self, entity: Product):
        # Add to database
        self.session.add(entity)

    async def get_by_sku(self, sku: str):
        result = await self.session.execute(select(Product).where(Product.sku == sku))
        # scalars() extracts Product instances from the result rows
        # first() returns the first Product found, or None if no match exists        
        return result.scalars().first()