from fastapi import FastAPI

from src.router import auth_router, user_router, todo_router


app = FastAPI(title="Todo API")

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(todo_router)
