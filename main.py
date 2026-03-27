from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from database import Base, engine
from models.user import User
from models.task import Task
from router.user_router import router as user_router
from router.auth_router import router as auth_router
from router.task_router import router as task_router

app = FastAPI(redirect_slashes=False)

Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "http://localhost:3000",

    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router)
app.include_router(user_router)
app.include_router(auth_router)