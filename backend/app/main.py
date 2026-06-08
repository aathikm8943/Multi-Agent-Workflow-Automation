from fastapi import FastAPI

from .api.routers import router as api_router
from .core.dependencies import redis_client

app = FastAPI(
    title="Multi-Agent Workflow Automation",
    version="0.1.0",
    description="FastAPI backend exposing a multi-agent LangGraph pipeline with Redis-backed agent memory.",
)

app.include_router(api_router, prefix="/api/v1")


@app.on_event("startup")
async def startup_event() -> None:
    await redis_client.initialize()


@app.on_event("shutdown")
async def shutdown_event() -> None:
    await redis_client.close()
