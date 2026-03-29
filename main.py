from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
from contextlib import asynccontextmanager


from database import Base, engine, MEDIA_DIR
from routers.category_router import router as category_router
from routers.new_router import router as new_router


async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@asynccontextmanager
async def lifespan(app:FastAPI):
    await init_db()
    yield

app=FastAPI(lifespan=lifespan)

app.mount(f"/{MEDIA_DIR}", StaticFiles(directory="media"), name="media")

app.include_router(category_router)
app.include_router(new_router)

if __name__ == '__main__':
    uvicorn.run(app)
