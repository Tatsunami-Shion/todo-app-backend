from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.base import Base
from app.db.session import engine
from app.api.routers.task import router as task_router
from app.api.routers.category import router1 as category_router

#docker run --name pg-container -e POSTGRES_PASSWORD=admin -v pg-data:/var/lib/postgresql -d -p 15432:5432 postgres
#docker rm -f pg-container 
#docker ps
#docker exec -it pg-container psql -U postgres
#uvicorn app.main:app --port 8080 --reload
#docker volume create pg-data

    
@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield



app = FastAPI(lifespan=lifespan)
app.include_router(router=task_router)
app.include_router(router=category_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)   