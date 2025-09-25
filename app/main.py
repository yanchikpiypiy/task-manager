import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from app.core.config import settings
from app.routers import (
    auth,
    healthcheck,
    project,
    ticket,
    user,
    workspace,
    workspace_member,
)

app = FastAPI()


logger.add("logs/app.log", rotation="250 MB", compression="zip", level="INFO")

app.include_router(healthcheck.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(workspace.router)
app.include_router(workspace_member.router)
app.include_router(project.router)
app.include_router(ticket.router)
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
    )
