from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app import crud, schemas
from api.dependencies import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Agent)
async def create_agent(*, db: AsyncSession = Depends(get_db), agent_in: schemas.AgentCreate):
    agent = await crud.agent.create(db=db, obj_in=agent_in)
    return agent

@router.get("/", response_model=List[schemas.Agent])
async def read_agents(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    agents = await crud.agent.get_multi(db, skip=skip, limit=limit)
    return agents

@router.get("/{agent_id}", response_model=schemas.Agent)
async def read_agent(agent_id: int, db: AsyncSession = Depends(get_db)):
    agent = await crud.agent.get(db=db, id=agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent

@router.put("/{agent_id}", response_model=schemas.Agent)
async def update_agent(agent_id: int, agent_in: schemas.AgentUpdate, db: AsyncSession = Depends(get_db)):
    agent = await crud.agent.get(db=db, id=agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    agent = await crud.agent.update(db=db, db_obj=agent, obj_in=agent_in)
    return agent

@router.delete("/{agent_id}", response_model=schemas.Agent)
async def delete_agent(agent_id: int, db: AsyncSession = Depends(get_db)):
    agent = await crud.agent.remove(db=db, id=agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent
