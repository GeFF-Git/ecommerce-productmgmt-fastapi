import logging
from fastapi import APIRouter, Depends, HTTPException, status
from src.app.domain.schemas.product import ProductCreate, ProductResponse
from src.app.api.deps import get_uow, get_ai_provider
from src.app.infrastructure.db.uow import UnitOfWork
from src.app.infrastructure.db.models.product import Product
from src.app.domain.interfaces.ai_provider import IAIProvider

# Configure logger for this module
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/", response_model=ProductResponse)
async def create_product(data: ProductCreate, uow: UnitOfWork = Depends(get_uow)):
    async with uow:
        try:
            product = Product(**data.model_dump())
            await uow.products.add(product)
            await uow.commit()
            await uow.refresh(product)
            return product
        except Exception as e:
            logger.error(f"Error creating product: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create product: {str(e)}"
            )

@router.post("/{id}/generate-description")
async def generate_description(
    id: int,
    uow: UnitOfWork = Depends(get_uow),
    ai: IAIProvider = Depends(get_ai_provider)
):
    async with uow:
        # Step 1: Fetch the product from database
        try:
            print(f"service ai provider", ai)
            product = await uow.products.get_by_id(id)
        except Exception as e:
            logger.error(f"Database error while fetching product {id}: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error: {str(e)}"
            )
        
        # Step 2: Check if product exists
        if not product:
            logger.warning(f"Product with id {id} not found")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with id {id} not found"
            )
        
        # Step 3: Generate description using AI provider
        prompt = f"Describe a product named {product.name}"
        try:
            logger.info(f"Generating description for product {id} (name: {product.name})")
            desc = await ai.generate_text(prompt)
        except ConnectionError as e:
            logger.error(f"AI service connection error: {e}")
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="AI service is unavailable. Please ensure Ollama is running at http://localhost:11434"
            )
        except Exception as e:
            logger.error(f"AI generation error for product {id}: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to generate description: {str(e)}"
            )
        
        # Step 4: Update product with generated description
        try:
            product.description = desc
            # await uow.commit()
            logger.info(f"Successfully updated description for product {id}")
        except Exception as e:
            logger.error(f"Database error while updating product {id}: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to save generated description: {str(e)}"
            )
        
        return {"id": id, "generated_description": desc}