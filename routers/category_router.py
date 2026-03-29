from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, APIRouter


import crud
from schemas import CategoryCreate, CategoryResponse
from database import get_db

router=APIRouter(tags=["Category"], prefix="/category")

@router.post("/", response_model=CategoryResponse)
async def category_create_endpoint(category:CategoryCreate, db:AsyncSession=Depends(get_db)):
    return await crud.create_category(category, db)

@router.get("/", response_model=list[CategoryResponse])
async def read_categories_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_categories(db)

@router.get("/{category_id}/", response_model=CategoryResponse)
async def read_category_endpoint(category_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.read_category(category_id, db)

@router.put("/{category_id}/", response_model=CategoryResponse)
async def update_category_endpoint(category_id:int, category:CategoryCreate, db:AsyncSession=Depends(get_db)):
    return await crud.update_category(category, category_id, db)

@router.delete("/{category_id}/", response_model=dict)
async def delete_category_endpoint(category_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.delete_category(category_id, db)
