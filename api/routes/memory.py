from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app import crud, schemas
from api.dependencies import get_db

router = APIRouter()

@router.post("/", response_model=schemas.AgentMemory)
async def create_memory(*, db: AsyncSession = Depends(get_db), memory_in: schemas.AgentMemoryCreate):
    memory = await crud.memory.create(db=db, obj_in=memory_in)
    return memory

@router.get("/agent/{agent_id}", response_model=List[schemas.AgentMemory])
async def read_agent_memories(agent_id: int, skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    memories = await crud.memory.get_by_agent(db=db, agent_id=agent_id, skip=skip, limit=limit)
    return memories
