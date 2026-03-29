from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, UploadFile, APIRouter


import crud
from schemas import NewCreate, NewResponse, NewPartialUpdate, NewDeleteResponse
from database import get_db

router=APIRouter(tags=["New"], prefix="/new")

@router.post("/", response_model=NewResponse)
async def create_new_endpoint(name:str,
                              summery:str,
                              category_id:int,
                              image:UploadFile=None,
                              video:UploadFile=None,
                              info:UploadFile=None,
                              db:AsyncSession=Depends(get_db)):
    new=NewCreate(name=name, summery=summery, category_id=category_id)
    return await crud.create_new(new, db, image, video, info)



@router.get("/", response_model=list[NewResponse])
async def read_news_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_news(db)

@router.get("/{new_id}/", response_model=NewResponse)
async def read_new_endpoint(new_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.read_new(new_id, db)

@router.put("/{new_id}/", response_model=NewResponse)
async def update_new_endpoint(new_id:int, new:NewCreate, db:AsyncSession=Depends(get_db)):
    return await crud.update_new(new, new_id, db)

@router.patch("/{new_id}/", response_model=NewResponse)
async def update_new_endpoint(new_id:int, new:NewPartialUpdate, db:AsyncSession=Depends(get_db)):
    return await crud.partial_update_new(new, new_id, db)

@router.delete("/{new_id}/", response_model=NewResponse)
async def delete_category_endpoint(new_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.delete_new(new_id, db)
