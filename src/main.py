from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.database import init_db
from src.router import auth_router, user_router, todo_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(title="Todo API", lifespan=lifespan)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(todo_router)
