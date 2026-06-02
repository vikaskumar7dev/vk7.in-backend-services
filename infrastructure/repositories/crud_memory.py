from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from infrastructure.repositories.base import CRUDBase
from domain.models.memory import AgentMemory
from schema.memory import AgentMemoryCreate, AgentMemoryBase

class CRUDMemory(CRUDBase[AgentMemory, AgentMemoryCreate, AgentMemoryBase]):
    async def get_by_agent(self, db: AsyncSession, *, agent_id: int, skip: int = 0, limit: int = 100) -> List[AgentMemory]:
        result = await db.execute(select(self.model).filter(self.model.agent_id == agent_id).offset(skip).limit(limit))
        return result.scalars().all()

memory = CRUDMemory(AgentMemory)
