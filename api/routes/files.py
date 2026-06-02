from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app import crud, schemas
from api.dependencies import get_db

router = APIRouter()

@router.post("/", response_model=schemas.AgentFile)
async def create_file(*, db: AsyncSession = Depends(get_db), file_in: schemas.AgentFileCreate):
    file = await crud.file.create(db=db, obj_in=file_in)
    return file

@router.get("/", response_model=List[schemas.AgentFile])
async def read_files(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    files = await crud.file.get_multi(db, skip=skip, limit=limit)
    return files

@router.get("/{file_id}", response_model=schemas.AgentFile)
async def read_file(file_id: int, db: AsyncSession = Depends(get_db)):
    file = await crud.file.get(db=db, id=file_id)
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    return file
