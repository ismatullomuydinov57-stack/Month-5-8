from markdown_it.rules_inline import image
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, UploadFile
from pathlib import Path
import shutil


from schemas import CategoryCreate, CategoryResponse, NewCreate, NewResponse, NewPartialUpdate, NewDeleteResponse
from models import Category, New
from database import MEDIA_DIR




async def create_category(category:CategoryCreate, db:AsyncSession)->CategoryResponse:
    category_db=Category(**category.model_dump())
    db.add(category_db)
    await db.commit()
    await db.refresh(category_db)
    return CategoryResponse.model_validate(category_db)

async def read_categories(db:AsyncSession)-> list[CategoryResponse]:
    results=await db.execute(select(Category))
    return [CategoryResponse.model_validate(category) for category in results.scalars().all()]

async def read_category(category_id:int, db:AsyncSession)-> CategoryResponse:
    category=await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=400, detail="category not found")
    return CategoryResponse.model_validate(category)

async def update_category(category:CategoryCreate, category_id:int, db:AsyncSession)-> CategoryResponse:
    db_category=await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=400, detail="category not found")
    for attr, value in category.__dict__.items():
        setattr(category, attr, value)

    await db.commit()
    await db.refresh(db_category)
    return CategoryResponse.model_validate(db_category)

async def delete_category(category_id:int, db:AsyncSession)-> dict:
    category = await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="category not found")
    await db.delete(category)
    await db.commit()
    return {"mesaage":"category deleted successfully"}


async def create_new(new:NewCreate, db:AsyncSession, image:UploadFile=None, video:UploadFile=None,info:UploadFile=None )-> NewResponse:
    if image:
        image_extension=image.filename.split(".")[-1]
        if image_extension.lower() not in ["jpg", "jpeg", "png", "bmp"]:
            raise HTTPException(status_code=400, detail="file type if not compatible")

    if video:
        video_extension=video.filename.split(".")[-1]
        if video_extension not in ["mp4", "avi", "mow"]:
            raise HTTPException(status_code=400, detail="file type is not compatible")

    if info:
        info_entension=info.filename.split("."[-1])
        if info_entension not in ["pdf"]:
            raise HTTPException(status_code=400,detail="file type is not compatible")

    db_new=New(**new.model_dump())
    db.add(db_new)
    await db.commit()
    await db.refresh(db_new)

    if image:
        image_path=Path(MEDIA_DIR) / f"new_{db_new.id}_image.{image_extension}"
        with image_path.open(mode="wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
            db_new.image=str(image_path)

    if video:
        video_path=Path(MEDIA_DIR) / f"video_{db_new.id}_video.{video_extension}"
        with video_path.open(mode="wb") as buffer:
            shutil.copyfileobj(video.file, buffer)
            db_new.video=str(video_path)

    if info:
        info_path=Path(MEDIA_DIR) / f"new_{db_new.id}_info.{info_entension}"
        with info_path.open(mode="wb") as buffer:
            shutil.copyfileobj(info.file, buffer)
            db_new.info=str(info_path)

    db.add(db_new)
    await db.commit()
    await db.refresh(db_new)
    return NewResponse.model_validate(db_new)




async def read_news(db:AsyncSession)->list[NewResponse]:
    results=await db.execute(select(New))
    return [NewResponse.model_validate(new) for new in results.scalars().all()]

async def read_new(new_id:int, db:AsyncSession)->NewResponse:
    new=await db.get(New, new_id)
    if not new:
        raise HTTPException(status_code=400, detail="new not found")
    return NewResponse.model_validate(new)

async def update_new(new:NewCreate, new_id:int, db:AsyncSession)-> NewResponse:
    db_new=await db.get(New, new_id)
    if not new:
        raise HTTPException(status_code=400, detail="new not found")
    for attr, value in new.__dict__.items():
        setattr(new, attr, value)
    await db.commit()
    await db.refresh(db_new)
    return  NewResponse.model_validate(db_new)


async def partial_update_new(new:NewPartialUpdate, new_id:int, db:AsyncSession)-> NewResponse:
    db_new=await db.get(New, new_id)
    if not new:
        raise HTTPException(status_code=400, detail="new not found")
    for attr, value in new.__dict__.items():
        if value:
           setattr(new, attr, value)
    await db.commit()
    await db.refresh(db_new)
    return  NewResponse.model_validate(db_new)


async def delete_new(new_id:int, db:AsyncSession)-> NewDeleteResponse:
    new=await db.get(New, new_id)
    if not new:
        raise HTTPException(status_code=400, detail="new not found")
    await db.delete(new)
    await db.commit()
    return NewDeleteResponse(**{"mesaage":"new deleted successfully"})









