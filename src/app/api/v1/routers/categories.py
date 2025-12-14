from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from src.app.domain.schemas.category import CategoryCreate, CategoryResponse, CategoryAttributeCreate
from src.app.api.deps import get_uow
from src.app.infrastructure.db.uow import UnitOfWork
from src.app.infrastructure.db.models.category import Category, CategoryAttribute

router = APIRouter()

@router.get("/", response_model=List[CategoryResponse])
async def get_all_categories(uow: UnitOfWork = Depends(get_uow)):
    async with uow:
        # We might want to ensure attributes are loaded if the schema requires them
        # For simple listing, get_all is fine. If Schema has 'attributes', SQLA lazy loading handles it 
        # (but explicitly loading in repo is better for async)
        categories = await uow.categories.get_all()
        return categories

@router.get("/{id}", response_model=CategoryResponse)
async def get_category(id: int, uow: UnitOfWork = Depends(get_uow)):
    async with uow:
        category = await uow.categories.get_with_attributes(id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        return category

@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(data: CategoryCreate, uow: UnitOfWork = Depends(get_uow)):
    async with uow:
        # Manual mapping for granular control (or use auto-mapper if preferred)
        category = Category(
            name=data.name,
            description=data.description
        )
        
        # Handle nested attribute creation
        if data.attributes:
            for attr_data in data.attributes:
                attr = CategoryAttribute(
                    name=attr_data.name,
                    display_name=attr_data.display_name,
                    data_type_id=attr_data.data_type_id
                )
                category.attributes.append(attr)

        await uow.categories.add(category)
        await uow.commit()
        await uow.refresh(category)
        return category

@router.post("/{id}/attributes", status_code=status.HTTP_201_CREATED)
async def add_attribute(id: int, data: CategoryAttributeCreate, uow: UnitOfWork = Depends(get_uow)):
    async with uow:
        category = await uow.categories.get_by_id(id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        
        new_attr = CategoryAttribute(
            category_id=id,
            name=data.name,
            display_name=data.display_name,
            data_type_id=data.data_type_id
        )
        # We can add directly to session or via category relationship
        # Adding to session is often cleaner for single child inserts
        uow.session.add(new_attr)
        await uow.commit()
        return {"message": "Attribute added successfully"}