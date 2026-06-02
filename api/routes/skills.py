from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app import crud, schemas
from api.dependencies import get_db

router = APIRouter()

@router.post("/", response_model=schemas.AgentSkill)
async def create_skill(*, db: AsyncSession = Depends(get_db), skill_in: schemas.AgentSkillCreate):
    skill = await crud.skill.create(db=db, obj_in=skill_in)
    return skill

@router.get("/", response_model=List[schemas.AgentSkill])
async def read_skills(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    skills = await crud.skill.get_multi(db, skip=skip, limit=limit)
    return skills

@router.get("/{skill_id}", response_model=schemas.AgentSkill)
async def read_skill(skill_id: int, db: AsyncSession = Depends(get_db)):
    skill = await crud.skill.get(db=db, id=skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    return skill
