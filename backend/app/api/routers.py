from fastapi import APIRouter, Depends, HTTPException
from redis.asyncio import Redis

from ..agents.service import AgentOrchestrator
from ..core.dependencies import get_redis
from ..schemas.request import TaskRequest
from ..schemas.response import TaskResponse

router = APIRouter()


@router.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "multi-agent-workflow-backend"}


@router.post("/task", response_model=TaskResponse)
async def run_task(request: TaskRequest, redis: Redis = Depends(get_redis)) -> TaskResponse:
    orchestrator = AgentOrchestrator()
    try:
        task_response = await orchestrator.execute_task(request.task, redis)
        return task_response
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
