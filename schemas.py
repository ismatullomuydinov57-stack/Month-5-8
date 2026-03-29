from pydantic import BaseModel
from typing import Optional


class CategoryCreate(BaseModel):
    name:str

class CategoryResponse(CategoryCreate):
    id:int

    class Config:
        from_attributes=True

class NewCreate(BaseModel):
    name:str
    summery:str
    category_id:int
    image:Optional[str]=None
    video:Optional[str]=None
    info:Optional[str]=None

class NewResponse(NewCreate):
    id:int

    category:CategoryResponse

    class Config:
        from_attributes=True

class NewPartialUpdate(BaseModel):
    name: Optional[str] = None
    summery: Optional[str] = None
    category_id: Optional[int]=None
    image: Optional[str] = None
    video: Optional[str] = None
    info: Optional[str] = None

class NewDeleteResponse(BaseModel):
    message:str


















