from fastapi import APIRouter, Depends
from src.app.domain.schemas.product import ProductCreate, ProductResponse
from src.app.api.deps import get_uow, get_ai_provider
from src.app.infrastructure.db.uow import UnitOfWork
from src.app.infrastructure.db.models.product import Product
from src.app.domain.interfaces.ai_provider import IAIProvider

router = APIRouter()

@router.post("/", response_model=ProductResponse)
async def create_product(data: ProductCreate, uow: UnitOfWork = Depends(get_uow)):
    async with uow:
        product = Product(**data.model_dump())
        await uow.products.add(product)
        await uow.commit()
        await uow.refresh(product)
        return product

@router.post("/{id}/generate-description")
async def generate_description(
    id: int,
    uow: UnitOfWork = Depends(get_uow),
    ai: IAIProvider = Depends(get_ai_provider)
):
    async with uow:
        product = await uow.products.get_by_id(id)
        if not product:
            return {"error": "Product not found"}
        
        prompt = f"Describe a product named {product.name}"
        desc = await ai.generate_text(prompt)
        
        product.description = desc
        await uow.commit()
        
        return {"id": id, "generated_description": desc}