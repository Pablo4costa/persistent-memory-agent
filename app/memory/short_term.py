import redis.asyncio as redis
from typing import Optional
import json
import os

class ShortTermMemory:
    def __init__(self):
        self.redis = redis.from_url(
            os.getenv("REDIS_URL", "redis://localhost:6379"),
            decode_responses=True
        )
        self.ttl = 3600  # 1 hora de vida por sesión

    async def save(self, session_id: str, messages: list) -> None:
        key = f"session:{session_id}"
        await self.redis.setex(key, self.ttl, json.dumps(messages))

    async def load(self, session_id: str) -> list:
        key = f"session:{session_id}"
        data = await self.redis.get(key)
        return json.loads(data) if data else []

    async def clear(self, session_id: str) -> None:
        key = f"session:{session_id}"
        await self.redis.delete(key)

    async def close(self):
        await self.redis.aclose()