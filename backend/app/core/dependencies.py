from typing import AsyncIterator

from redis.asyncio import Redis

from .config import settings


class RedisClient:
    def __init__(self, url: str) -> None:
        self.url = url
        self.client: Redis | None = None

    async def initialize(self) -> None:
        if self.client is None:
            self.client = Redis.from_url(self.url, decode_responses=True)
            try:
                await self.client.ping()
            except Exception:
                self.client = None

    async def close(self) -> None:
        if self.client is not None:
            await self.client.close()
            self.client = None


redis_client = RedisClient(settings.redis_url)


async def get_redis() -> AsyncIterator[Redis]:
    if redis_client.client is None:
        await redis_client.initialize()
    yield redis_client.client
