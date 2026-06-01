from redis.asyncio import Redis

from ..core.config import settings


class AgentMemory:
    def __init__(self, redis: Redis) -> None:
        self.redis = redis

    async def recall_context(self, task: str) -> str | None:
        return await self.redis.get(f"{settings.agent_namespace}:memory:{task}")

    async def persist_context(self, task: str, summary: str) -> None:
        await self.redis.set(f"{settings.agent_namespace}:memory:{task}", summary, ex=3600)
