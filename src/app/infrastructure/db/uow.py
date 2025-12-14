from src.app.infrastructure.db.repos.product_repo import ProductRepository
from src.app.infrastructure.db.repos.category_repo import CategoryRepository

class UnitOfWork:
    def __init__(self, session):
        self.session = session
        self.products = ProductRepository(session)
        self.categories = CategoryRepository(session)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            await self.session.rollback()
        else:
            await self.session.close()

    async def commit(self):
        await self.session.commit()
    
    async def refresh(self, entity):
        await self.session.refresh(entity)