from typing import Optional

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey

from database import Base

class Category(Base):
    __tablename__ = "categories"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100))

    news:Mapped[list[New]]=relationship("New", back_populates="category")

class New(Base):
    __tablename__ = "news"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    summery:Mapped[str]=mapped_column(String(100))
    category_id:Mapped[int]=mapped_column(ForeignKey("categories.id"))
    image:Mapped[Optional[str]]=mapped_column(nullable=True)
    video:Mapped[Optional[str]]=mapped_column(nullable=True)
    info: Mapped[Optional[str]] = mapped_column(nullable=True)

    category:Mapped[Category]=relationship("Category", back_populates="news")











