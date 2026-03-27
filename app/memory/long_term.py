import asyncpg
import os
from typing import Optional
from datetime import datetime

class LongTermMemory:
    def __init__(self):
        self.pool = None

    async def connect(self):
        self.pool = await asyncpg.create_pool(
            os.getenv("DATABASE_URL")
        )
        await self._create_tables()

    async def _create_tables(self):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id SERIAL PRIMARY KEY,
                    user_id TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT NOW()
                )
            """)

    async def save(self, user_id: str, content: str) -> None:
        async with self.pool.acquire() as conn:
            await conn.execute(
                "INSERT INTO memories (user_id, content) VALUES ($1, $2)",
                user_id, content
            )

    async def load(self, user_id: str, limit: int = 10) -> list:
        async with self.pool.acquire() as conn:
            rows = await conn.fetch(
                """SELECT content, created_at FROM memories
                   WHERE user_id = $1
                   ORDER BY created_at DESC
                   LIMIT $2""",
                user_id, limit
            )
            return [dict(row) for row in rows]

    async def close(self):
        await self.pool.close()