from sqlalchemy import select
from sqlalchemy.orm import selectinload
from src.app.infrastructure.db.models.category import Category
from src.app.domain.interfaces.repositories import ICategoryRepository

class CategoryRepository(ICategoryRepository[Category]):
    def __init__(self, session):
        self.session = session

    async def get_by_id(self, id: int):
        return await self.session.get(Category, id)

    async def get_all(self):
        result = await self.session.execute(select(Category))
        return result.scalars().all()

    async def add(self, entity: Category):
        self.session.add(entity)

    async def get_with_attributes(self, id: int):
        # SQLAlchemy async with selectinload is efficient for related collections
        stmt = select(Category).options(selectinload(Category.attributes)).where(Category.id == id)
        result = await self.session.execute(stmt)
        return result.scalars().first()